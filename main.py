"""Validate the fixed test excuse and preserve its bytes in the output artifact."""

import os
from pathlib import Path


def load_sentence() -> bytes:
    source = Path(__file__).resolve().parent / "sentence.txt"
    payload = source.read_bytes()
    if not payload.isascii():
        raise ValueError("sentence.txt must contain ASCII text only.")

    sentence = payload.decode("ascii")
    if not 1 <= len(sentence) <= 140:
        raise ValueError("sentence.txt must contain between 1 and 140 characters.")
    if not sentence.strip():
        raise ValueError("sentence.txt cannot consist only of whitespace.")
    if any(marker in sentence for marker in "\n\r\v\f\x1c\x1d\x1e"):
        raise ValueError("sentence.txt must be one line without a trailing newline.")
    return payload


def main() -> None:
    output_directory = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    if not output_directory.is_absolute():
        raise ValueError("MAKEFUN_OUTPUT_DIR must be an absolute directory path.")

    content = load_sentence()
    output_directory.mkdir(parents=True, exist_ok=True)
    artifact = output_directory / "entry.txt"
    artifact.write_bytes(content)


if __name__ == "__main__":
    main()
