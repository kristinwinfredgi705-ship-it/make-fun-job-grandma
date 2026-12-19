"""Explain Your Job to Grandma in One Line.

Writes one sentence, at most 25 words, explaining a modern job in
plain words a grandmother would follow at once: the job is named,
then translated into a shop-and-receipts picture she already knows,
and the laugh turns back on her in the last three words.
"""

import os

# Twenty-one words, one sentence. A data analyst becomes someone
# who reads shop receipts by the million, and the secret biscuit
# habit being caught turns out to start with Grandma herself.
LINE = (
    "Grandma, I'm a data analyst: I read shop receipts by the "
    "million to catch everyone's secret biscuit habit, starting "
    "with yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
