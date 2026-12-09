import os

ENTRY = (
    "Long ETH: after falling 13% in a week to $1,437, a dovish Fed rate cut "
    "and dot plot on Dec 10 lifts risk assets and ETH rallies. "
    "Invalidated by a daily close below $1,400."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
