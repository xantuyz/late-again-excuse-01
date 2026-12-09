"""Late Again: The One-Line Excuse-Off -- entry program.

Writes a single one-line late-arrival excuse (116 characters, pure ASCII,
no trailing newline) to <output dir>/entry.txt. The output directory is
/output by default and can be overridden with MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "Sorry I'm late; the bus was on time and so was I, but the driver stopped for coffee and took the whole bus with him."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line (no newline characters)")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("ENTRY must be 1-140 characters, got %d" % len(ENTRY))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    data = ENTRY.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
