"""Write the crypto headline entry to /output/entry.txt."""

import os

# Entry gate: the headline must be 1-200 characters (this entry is 61).
ENTRY = "Crypto, 17, Dies Peacefully; Millions of Lambos Left Orphaned"

assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} is outside the 1-200 character gate"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match embedded entry"


if __name__ == "__main__":
    main()
