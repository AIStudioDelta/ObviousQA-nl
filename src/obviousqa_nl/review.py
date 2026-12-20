"""Gradio app for a human pass over the Dutch test split.

Answer questions to measure human accuracy, and report questions whose
translation, answer key or wording looks wrong. Both are appended as JSON lines:

    review/answers.jsonl   one line per answered question (the first answer counts)
    review/reports.jsonl   one line per report

Run:
    uv run --group review obviousqa-review [--port 7860] [--seed 0]
"""

import argparse
import json
import random
import threading
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import gradio as gr

ROOT = Path(__file__).resolve().parents[2]
TEST = ROOT / "data" / "test.jsonl"
REVIEW = ROOT / "review"
ANSWERS = REVIEW / "answers.jsonl"
REPORTS = REVIEW / "reports.jsonl"

REPORT_CATEGORIES = [
    "Translation error or unnatural Dutch",
    "Answer key wrong",
    "Ambiguous or more than one correct answer",
    "Paraphrase changes the meaning",
    "Other",
]

_lock = threading.Lock()


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def append_jsonl(path: Path, record: dict) -> None:
    with _lock:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Review:
    def __init__(self, seed: int):
        self.rows = {r["id"]: r for r in load_jsonl(TEST)}
        self.order = sorted(self.rows)
        random.Random(seed).shuffle(self.order)
        self.answers: dict[str, dict] = {}
        for a in load_jsonl(ANSWERS):
            self.answers.setdefault(a["id"], a)  # first answer counts
        self.reports = load_jsonl(REPORTS)

    def next_unanswered(self) -> str | None:
        return next((i for i in self.order if i not in self.answers), None)

    def answer(self, row_id: str, choice: str, seconds: float, revealed: bool) -> dict:
        row = self.rows[row_id]
        record = {
            "id": row_id,
            "answer": choice,
            "correct": choice == row["answer"],
            "seconds": round(seconds, 1),
            "feedback_shown": revealed,
            "time": now(),
        }
        append_jsonl(ANSWERS, record)
        self.answers[row_id] = record
        return record

    def report(self, row_id: str, category: str, note: str) -> None:
        row = self.rows[row_id]
        record = {
            "id": row_id,
            "category": category,
            "note": note.strip(),
            "question": row["question"],
            "choices": row["choices"],
            "answer": row["answer"],
            "question_en": row["question_en"],
            "choices_en": row["choices_en"],
            "answer_en": row["answer_en"],
            "reviewer_answer": self.answers.get(row_id, {}).get("answer"),
            "time": now(),
        }
        append_jsonl(REPORTS, record)
        self.reports.append(record)

    def stats(self) -> str:
        done = self.answers
        if not done:
            return f"No answers yet. {len(self.reports)} reports."
        ok = lambda i: done[i]["correct"]
        n_ok = sum(ok(i) for i in done)

        pairs = defaultdict(list)
        for i, r in self.rows.items():
            if r["pair_id"]:
                pairs[r["pair_id"]].append(i)
        full_pairs = [ids for ids in pairs.values() if all(i in done for i in ids)]
        pair_ok = sum(all(ok(i) for i in ids) for ids in full_pairs)

        para = [(r["paraphrase_of"], i) for i, r in self.rows.items() if r["is_paraphrase"]]
        full_para = [(o, p) for o, p in para if o in done and p in done]
        cons_ok = sum(ok(o) and ok(p) for o, p in full_para)

        by_subset = defaultdict(lambda: [0, 0])
        for i in done:
            s = by_subset[self.rows[i]["subset"]]
            s[0] += ok(i)
            s[1] += 1
        seconds = sorted(a["seconds"] for a in done.values())

        pct = lambda a, b: f"{100 * a / b:.1f}% ({a}/{b})" if b else "n/a"
        lines = [
            "| Metric | Value |",
            "| --- | --- |",
            f"| Answered | {len(done)} / {len(self.rows)} |",
            f"| Item accuracy | {pct(n_ok, len(done))} |",
            f"| Pair accuracy (both questions of a pair right) | {pct(pair_ok, len(full_pairs))} |",
            f"| Consistency (original and paraphrase both right) | {pct(cons_ok, len(full_para))} |",
            f"| Median time per question | {seconds[len(seconds) // 2]:.1f} s |",
            f"| Reports | {len(self.reports)} |",
            "",
            "| Subset | Accuracy |",
            "| --- | --- |",
        ]
        lines += [f"| {s} | {pct(a, b)} |" for s, (a, b) in sorted(by_subset.items())]
        missed = [i for i in done if not ok(i)]
        if missed:
            lines += ["", "**Missed:** " + ", ".join(f"`{i}`" for i in sorted(missed))]
        return "\n".join(lines)


def build_app(review: Review) -> gr.Blocks:
    def progress() -> str:
        return f"**{len(review.answers)} / {len(review.rows)}** answered · {len(review.reports)} reports"

    def feedback(row_id: str) -> str:
        row, a = review.rows[row_id], review.answers[row_id]
        verdict = "✅ Correct" if a["correct"] else f"❌ Incorrect, the answer key says **{row['answer']}**"
        en_choices = " / ".join(row["choices_en"])
        return (f"{verdict}\n\nYou answered **{a['answer']}**.\n\n"
                f"<small>English original: {row['question_en']}<br>"
                f"Choices: {en_choices} · Answer: {row['answer_en']}</small>")

    def show(row_id: str | None, reveal: bool):
        """Return the outputs that display one question."""
        if row_id is None:
            return (None, "### All test questions are answered. See the results below.",
                    gr.Radio(choices=[], value=None, interactive=False),
                    gr.Button(interactive=False), "", progress(), time.time())
        row = review.rows[row_id]
        meta = f"<small>`{row_id}` · {row['subset']} · {row['topic']} · {row['format']}</small>"
        answered = review.answers.get(row_id)
        radio = gr.Radio(choices=row["choices"], value=answered["answer"] if answered else None,
                         interactive=answered is None)
        fb = feedback(row_id) if answered and (reveal or answered["feedback_shown"]) else (
            "Already answered." if answered else "")
        return (row_id, f"{meta}\n\n### {row['question']}", radio,
                gr.Button(interactive=answered is None), fb, progress(), time.time())

    def on_submit(row_id, choice, started, reveal):
        if row_id is None or row_id in review.answers:
            return gr.skip(), gr.skip(), gr.skip(), gr.skip()
        if not choice:
            return gr.skip(), gr.skip(), "Pick an answer first.", gr.skip()
        review.answer(row_id, choice, time.time() - started, reveal)
        fb = feedback(row_id) if reveal else "Saved."
        return gr.Radio(interactive=False), gr.Button(interactive=False), fb, progress()

    def on_next(reveal):
        return show(review.next_unanswered(), reveal)

    def on_jump(target, reveal):
        target = target.strip()
        if target not in review.rows:
            return (gr.skip(),) * 4 + (f"Unknown id `{target}`.",) + (gr.skip(),) * 2
        return show(target, reveal)

    def on_report(row_id, category, note):
        if row_id is None:
            return "No question selected.", gr.skip(), gr.skip(), gr.skip()
        if not category:
            return "Pick a category first.", gr.skip(), gr.skip(), gr.skip()
        review.report(row_id, category, note)
        return f"Reported `{row_id}`.", None, "", progress()

    with gr.Blocks(title="ObviousQA-nl review") as app:
        gr.Markdown("# ObviousQA-nl: human review of the test split\n"
                    "Answer each question as you normally would, without looking anything up. "
                    "The first answer you give counts. Report anything that looks wrong.")
        row_id = gr.State(None)
        started = gr.State(time.time())
        prog = gr.Markdown()
        with gr.Row():
            reveal = gr.Checkbox(value=True, label="Show the answer key and English original after answering")
            jump = gr.Textbox(label="Go to id", placeholder="e.g. GEN-P009a", scale=0, min_width=220)
        question = gr.Markdown()
        choices = gr.Radio(label="Your answer", choices=[])
        with gr.Row():
            submit = gr.Button("Submit answer", variant="primary")
            nxt = gr.Button("Next question")
        fb = gr.Markdown()

        with gr.Accordion("Report this question", open=False):
            category = gr.Radio(REPORT_CATEGORIES, label="What is wrong?")
            note = gr.Textbox(label="Note (optional)", lines=2,
                              placeholder="e.g. a better translation, or why the answer is wrong")
            report_btn = gr.Button("Send report")
            report_status = gr.Markdown()

        with gr.Accordion("Results", open=False):
            stats = gr.Markdown()
            refresh = gr.Button("Refresh results")

        shown = [row_id, question, choices, submit, fb, prog, started]
        app.load(on_next, reveal, shown)
        nxt.click(on_next, reveal, shown)
        jump.submit(on_jump, [jump, reveal], shown)
        submit.click(on_submit, [row_id, choices, started, reveal], [choices, submit, fb, prog])
        report_btn.click(on_report, [row_id, category, note], [report_status, category, note, prog])
        refresh.click(review.stats, None, stats)
    return app


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--port", type=int, default=7860)
    parser.add_argument("--seed", type=int, default=0, help="seed for the question order")
    args = parser.parse_args()
    build_app(Review(args.seed)).launch(server_port=args.port)
