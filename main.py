import os

LINE = (
    "situation report: mailman repelled, left shoe deceased, cat has "
    "unionized, bladder 94%. requesting cheese, walkies, and a lawyer "
    "who asks no follow-ups"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
