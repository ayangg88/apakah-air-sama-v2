from pathlib import Path

ENTRY = "Tidak — air itu adil: yang miskin minum dari sumur, yang kaya dari botol, yang patah hati dari matanya sendiri."


def validate_entry_text(text):
    if not isinstance(text, str) or not 1 <= len(text) <= 140:
        raise ValueError("text must be 1-140 characters long")
    # The competition gate accepts plain, single-line text only.
    if any(ord(character) < 32 or character in "\x85\u2028\u2029" for character in text):
        raise ValueError("text must contain exactly one line")
    if not text.strip():
        raise ValueError("text must not be whitespace only")


if __name__ == "__main__":
    validate_entry_text(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
