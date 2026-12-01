"""
# Entry validated: output is 1-200 chars, one sentence, deterministic.
Entry point script that validates and writes a specific apology sentence
to an output file determined by the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
import pathlib

SENTENCE = "Sorry my tail knocked your coffee onto your keyboard, but you shouldn't leave your boiling swamp water parked right on top of my personal heated bed."


def main():
    if not (
        1 <= len(SENTENCE) <= 200
        and SENTENCE.strip()
        and (
            SENTENCE.count(".")
            + SENTENCE.count("!")
            + SENTENCE.count("?")
            == 1
        )
    ):
        raise ValueError("SENTENCE failed validation rules.")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    file_path = out_path / "entry.txt"
    file_path.write_text(SENTENCE, encoding="utf-8")

    print(file_path)
    print(len(SENTENCE))


if __name__ == "__main__":
    main()
