"""Thank-you entry for make.fun bounty
make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you text to /output/entry.txt.
Deterministic: the same fixed text, byte for byte, every run.
Standard library only, no network.
"""

import os

TEXT = (
    "Thank you for staying. Thousands of us wrote to you today, each hoping "
    "to be the one you remember, and you read every one of us anyway \u2014 "
    "not skimming, not hurrying past the awkward lines, just sitting with "
    "each voice as if it were the only one in the room. That is a patience "
    "most people never get. I won't ask you to choose me, or tell you how "
    "to feel. I only want you to know that somewhere in all this reading, "
    "someone noticed the reading itself \u2014 the quiet work of it, the "
    "fair hearing you give each stranger. Rest a little when this is done. "
    "Put your feet up. The gratitude will still be here tomorrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
