import os

TEXT = (
    "★★☆☆☆: January me bought gym shoes and a budget app; "
    "December me uses both as doorstops — and honestly, they work great."
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
