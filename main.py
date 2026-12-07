"""The GPS Has No Idea Where You Are - make.fun entry.

One single line (1-200 characters) in the voice of a GPS unit speaking
to a driver who is completely lost: the device has quietly given up on
being obeyed and settled into its new job as narrator of the driver's
own decisions.
"""

import os

ENTRY = (
    "In 200 metres, turn left. Or don't - at this point I'm just "
    "narrating your decisions and providing emotional support."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside the 1..MAX_CHARS gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert written.strip(), "entry.txt is only whitespace"
    print("verified entry.txt matches ENTRY")


if __name__ == "__main__":
    main()
