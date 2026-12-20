import os

ENTRY = "5 stars: It lets me snooze exactly twice, then plays my own 2 a.m. voice promising 'future me will handle it'\u2014future me gets up at 6:00 personally betrayed."


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
