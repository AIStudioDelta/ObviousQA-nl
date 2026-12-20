"""Export ObviousQA strings for translation and rebuild the dataset in Dutch.

Every unique English string (question, multiple-choice option, original wording)
is translated once. Translations live in ``translations/NN.nl.tsv`` as
``key<TAB>dutch`` lines, where key is a short hash of the English text, so the
same English string always gets the same Dutch string. Row-specific exceptions
go in ``translations/overrides.tsv`` as ``row_id<TAB>field<TAB>dutch`` where
field is ``question``, ``original_wording`` or ``choice:<index>``.

True/False and Yes/No choices are mapped mechanically and never translated.
"""

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

from huggingface_hub import snapshot_download

SOURCE_REPO = "Heronetic/ObviousQA"
ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "work" / "source"
TRANSLATIONS = ROOT / "translations"
DATA = ROOT / "data"

BATCH_SIZE = 250
FIXED = {"True": "Waar", "False": "Onwaar", "Yes": "Ja", "No": "Nee"}
SPLITS = ("train", "test")


def key(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]


def load_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def source_dir() -> Path:
    snapshot_download(
        SOURCE_REPO,
        repo_type="dataset",
        local_dir=WORK,
        allow_patterns=["data/*", "README.md"],
    )
    return WORK


def source_rows() -> dict[str, list[dict]]:
    src = source_dir()
    return {split: load_jsonl(src / "data" / f"{split}.jsonl") for split in SPLITS}


def group_key(row: dict) -> tuple:
    """Sort rows so that originals, paraphrases and minimal pairs sit together."""
    base = row["pair_id"] or row["id"]
    base = re.sub(r"-p$", "", base)
    return (row["subset"], base, row["id"])


def is_fixed(row: dict) -> bool:
    return row["format"] in ("true_false", "yes_no")


def export() -> None:
    rows = sorted((r for rs in source_rows().values() for r in rs), key=group_key)
    seen: set[str] = set()
    entries: list[tuple[str, str]] = []  # (key or "#", text)
    for row in rows:
        strings = [row["question"]]
        if row["original_wording"]:
            strings.append(row["original_wording"])
        if not is_fixed(row):
            strings.extend(row["choices"])
        new = [s for s in strings if s not in seen]
        if not new:
            continue
        entries.append(("#", f"{row['id']} {row['format']} answer={row['answer']!r}"))
        for s in new:
            seen.add(s)
            entries.append((key(s), s))

    TRANSLATIONS.mkdir(exist_ok=True)
    batch, count, n = [], 0, 0
    for k, text in entries:
        if k == "#" and count >= BATCH_SIZE:
            (TRANSLATIONS / f"{n:02d}.en.tsv").write_text("".join(batch), encoding="utf-8")
            batch, count, n = [], 0, n + 1
        batch.append(f"{k}\t{text}\n")
        count += k != "#"
    if batch:
        (TRANSLATIONS / f"{n:02d}.en.tsv").write_text("".join(batch), encoding="utf-8")
    print(f"{len(seen)} unique strings in {n + 1} batches under {TRANSLATIONS}")


def check() -> None:
    """Report, per batch, English keys without a Dutch line and Dutch keys not in the batch."""
    def keys(path: Path) -> list[str]:
        return [l.split("\t", 1)[0] for l in path.read_text(encoding="utf-8").splitlines()
                if l.strip() and not l.startswith("#")]
    for en in sorted(TRANSLATIONS.glob("*.en.tsv")):
        nl = en.with_name(en.name.replace(".en.", ".nl."))
        if not nl.exists():
            print(f"{en.name}: not translated")
            continue
        want, have = set(keys(en)), keys(nl)
        missing, extra = want - set(have), set(have) - want
        dupes = len(have) - len(set(have))
        status = "ok" if not (missing or extra or dupes) else f"missing={sorted(missing)} extra={sorted(extra)} dupes={dupes}"
        print(f"{nl.name}: {len(set(have))}/{len(want)} {status}")


def load_translations() -> tuple[dict[str, str], dict[tuple[str, str], str]]:
    table: dict[str, str] = {}
    for path in sorted(TRANSLATIONS.glob("*.nl.tsv")):
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip() or line.startswith("#"):
                continue
            k, sep, text = line.partition("\t")
            if not sep or not text.strip():
                sys.exit(f"{path.name}:{lineno}: malformed line")
            if k in table:
                sys.exit(f"{path.name}:{lineno}: duplicate key {k}")
            table[k] = text.strip()
    overrides: dict[tuple[str, str], str] = {}
    path = TRANSLATIONS / "overrides.tsv"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                row_id, field, text = line.split("\t")
                overrides[(row_id, field)] = text.strip()
    return table, overrides


def translate_row(row: dict, table: dict[str, str], overrides: dict, errors: list[str]) -> dict:
    def tr(text: str, field: str) -> str:
        if (row["id"], field) in overrides:
            return overrides[(row["id"], field)]
        if text in FIXED and is_fixed(row):
            return FIXED[text]
        nl = table.get(key(text))
        if nl is None:
            errors.append(f"{row['id']} {field}: missing translation for {text!r}")
            return text
        return nl

    choices = [tr(c, f"choice:{i}") for i, c in enumerate(row["choices"])]
    answer = choices[row["choices"].index(row["answer"])]
    out = dict(row)
    out["question"] = tr(row["question"], "question")
    out["choices"] = choices
    out["answer"] = answer
    if row["original_wording"]:
        out["original_wording"] = tr(row["original_wording"], "original_wording")
    out["question_en"] = row["question"]
    out["choices_en"] = row["choices"]
    out["answer_en"] = row["answer"]

    if len(set(choices)) != len(choices):
        errors.append(f"{row['id']}: duplicate Dutch choices {choices}")
    return out


def validate(by_id: dict[str, dict], errors: list[str]) -> None:
    # A paraphrase must not collapse onto its original in Dutch.
    for row in by_id.values():
        orig = by_id.get(row["paraphrase_of"] or "")
        if orig and orig["question"] == row["question"] and orig["question_en"] != row["question_en"]:
            errors.append(f"{row['id']}: paraphrase identical to {orig['id']} in Dutch: {row['question']!r}")
    # Distinct English questions should stay distinct unless they are marked duplicates.
    nl_to_en: dict[str, set[str]] = {}
    for row in by_id.values():
        nl_to_en.setdefault(row["question"], set()).add(row["question_en"])
    for nl, ens in nl_to_en.items():
        if len(ens) > 1:
            print(f"warning: {len(ens)} English questions share Dutch text {nl!r}: {sorted(ens)}")


def build() -> None:
    table, overrides = load_translations()
    src = source_dir()
    errors: list[str] = []
    translated: dict[str, list[dict]] = {}
    for split in SPLITS:
        translated[split] = [translate_row(r, table, overrides, errors) for r in load_jsonl(src / "data" / f"{split}.jsonl")]
    by_id = {r["id"]: r for rows in translated.values() for r in rows}
    validate(by_id, errors)
    if errors:
        print("\n".join(errors[:50]))
        sys.exit(f"{len(errors)} errors; nothing written")

    # Rebuild every file with the source layout: each config is a slice of the full splits.
    for path in sorted((src / "data").rglob("*.jsonl")):
        rel = path.relative_to(src / "data")
        write_jsonl(DATA / rel, [by_id[r["id"]] for r in load_jsonl(path)])
    print(f"wrote {sum(len(v) for v in translated.values())} rows; "
          f"{len(table)} translations, {len(overrides)} overrides")
    print(Counter(r["answer"] for r in by_id.values() if r["format"] != "multiple_choice"))
