"""Entry for the Funniest Robot Vacuum Dating Bio bounty.

One line: the dating-app bio a robot vacuum cleaner would write
about itself, in the machine's own voice.
"""

import os

ENTRY_TEXT = "Low-maintenance romantic who will sweep you off your feet daily, remember every corner of your place — then hide under the couch when it gets serious."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
