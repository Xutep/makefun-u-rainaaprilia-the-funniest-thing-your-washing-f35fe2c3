# SPDX-License-Identifier: MIT
"""Entry for make.fun bounty
u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3:
the funniest thing a washing machine would say.

Deterministic, stdlib-only. Writes one fixed first-person line in the
machine's voice to /output/entry.txt.
"""

import os

LINE = (
    "I've seen things in your pockets that would end marriages, "
    "and all I ask in return is that you clean my filter once in a while."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
