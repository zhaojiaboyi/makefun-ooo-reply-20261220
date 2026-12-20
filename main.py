"""Write the one-line out-of-office auto-reply to entry.txt (stdlib only)."""
import os
import sys

LINE = (
    "I am out of office until Monday; for emergencies, please panic in an "
    "orderly fashion and email my houseplant, who now has full authority, "
    "no mercy, and my parking spot."
)
LIMIT = 200


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, len(text)
    assert "\n" not in text
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
