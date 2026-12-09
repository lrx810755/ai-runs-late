"""Entry for make.fun: One Line, One Excuse: The AI Runs Late."""
import os

# The entry line: 116 characters, limit 140.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = (
    "Sorry I am late: I was stuck in traffic on the information superhighway, "
    "and my GPS kept recalculating my existence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
