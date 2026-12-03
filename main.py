from pathlib import Path

ENTRY = "Tidak — air itu adil: yang miskin minum dari sumur, yang kaya dari botol, yang patah hati dari matanya sendiri."


def validate(text):
    if not isinstance(text, str) or not 1 <= len(text) <= 140:
        raise ValueError("text must be 1-140 characters long")
    if any(character in text for character in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("text must contain exactly one line")
    if not text.strip():
        raise ValueError("text must not be whitespace only")


if __name__ == "__main__":
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
