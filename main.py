"""Left on read: one sentence, one excuse.

Construction: the delay is reframed as an overambitious film
production — a perfect reply, a sequel, stage fright at the author's
own standards — so the believable core (overthinking a text) carries
a sharp, quotable twist in the final phrase.
"""

import os

LIMIT = 240

ENTRY = (
    "I saw it, composed a reply so perfect it needed a sequel, "
    "panicked at my own standards, and have been in pre-production "
    "ever since."
)


def entry_path():
    """Choose $MAKEFUN_OUTPUT_DIR, else /output, else the cwd."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main():
    assert 1 <= len(ENTRY) + 1 <= LIMIT, f"{len(ENTRY) + 1} chars, limit {LIMIT}"
    assert "\n" not in ENTRY
    path = entry_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
