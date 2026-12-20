"""Dutch translation of the Heronetic/ObviousQA benchmark.

Usage:
    obviousqa-nl export   # download the source dataset and write translation batches
    obviousqa-nl check    # compare translated batches with their English batches
    obviousqa-nl build    # merge translations into data/ and validate
"""

import sys


def main() -> None:
    from obviousqa_nl import pipeline

    commands = {"export": pipeline.export, "build": pipeline.build, "check": pipeline.check}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]]()
