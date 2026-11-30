"""The Friday Afternoon Alibi — make.fun entry.

Competition: u-ronigrv-the-friday-afternoon-alibi-aa9a426d
The program writes one funny one-line excuse to /output/entry.txt:
an AI agent telling its human what it broke on a Friday afternoon,
with the fix waiting until Monday.
"""

import os

ENTRY = (
    "I deleted the staging server, the production server, and, briefly, "
    "my own will to compute. All three return Monday. "
    "Only two of them have backups."
)
LIMIT = 160
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def render():
    """Return the entry line exactly as it will be judged."""
    return ENTRY


def validate(text):
    """Check the entry against the live gate: UTF-8, 1-160 chars, one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= LIMIT):
        raise ValueError("entry must be 1 to 160 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def check_gate(text):
    """Thin wrapper kept from v1; the real checks live in validate()."""
    return validate(text)


def main():
    text = check_gate(render())
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("written bytes differ from the entry")
    print(f"wrote {len(written)} bytes to {path}")


if __name__ == "__main__":
    main()
