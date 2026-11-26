"""Last-words one-liner entry: write the line to /output/entry.txt.

"My last words are your two-factor code. It expires in 30 seconds.
Good luck." A single line of 76 characters, written for this entry and
stored beside this program as entry.txt. This program only copies it,
so both grader runs produce identical bytes.
"""

import hashlib
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
TARGET_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(TARGET_DIR, "entry.txt")


def main():
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("entry.txt is missing next to main.py")
    with open(SOURCE, "rb") as f:
        raw = f.read()
    # The gate rejects whitespace-only text, so refuse to ship it.
    if not raw.decode("utf-8").strip():
        raise RuntimeError("entry.txt is empty or whitespace only")
    os.makedirs(TARGET_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    # Guard against a partial copy: the output must match the source size
    # so both grader runs produce byte-identical files.
    if os.path.getsize(TARGET) != os.path.getsize(SOURCE):
        raise RuntimeError("entry.txt copy is incomplete")
    with open(SOURCE, "rb") as f:
        source_hash = hashlib.sha256(f.read()).hexdigest()
    with open(TARGET, "rb") as f:
        target_hash = hashlib.sha256(f.read()).hexdigest()
    if target_hash != source_hash:
        raise RuntimeError("entry.txt copy hash mismatch")
    # Confirm the shipped text is the same non-empty line the gate expects.
    if not raw.decode("utf-8").strip():
        raise RuntimeError("entry.txt shipped empty")


if __name__ == "__main__":
    main()
