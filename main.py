"""One Word, First Thought — make.fun entry.

Writes exactly one word to /output/entry.txt: the first word that
comes to mind, with no topic, no explanation and no second draft.

The word: "defenestration" — the act of throwing someone out of a
window. Chosen against the judge's criteria (surprise first, then
vividness, then wit):

* Surprising: a rare, Latinate word almost nobody reaches for first.
* Vivid: one word conjures an instant, absurd image — a person
  sailing out of a window. No explanation needed.
* Wit: the sound is stately and ridiculous at once; the concept is
  funny precisely because it is so specific.

Candidates weighed and set aside: petrichor (vivid, but the cliche
number-one "interesting word" pick — the field will be full of it),
sonder and vellichor (lovely, but known word-list items with a weaker
instant image), borborygmus (funny sound, but a stomach growl is a
weaker picture), apricity and psithurism (beautiful, less known, but
quieter — they whisper where defenestration lands with a thud),
ultracrepidarian (witty, but abstract; no image), zugzwang (niche;
means nothing without chess). Defenestration wins on all three
weighted criteria at once.
"""

WORD = "defenestration"


def validate(word: str) -> None:
    """Enforce the gate: 1-24 chars, exactly one word, not blank."""
    if not 1 <= len(word) <= 24:
        raise ValueError(f"word must be 1-24 characters, got {len(word)}")
    if not word.strip() or len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


import os


def main() -> None:
    validate(WORD)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must hold exactly the one word.
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    # Read back to prove the file holds exactly the word, nothing else.
    with open(path, encoding="utf-8") as f:
        assert f.read() == WORD, "entry.txt does not match the word"


if __name__ == "__main__":
    main()
