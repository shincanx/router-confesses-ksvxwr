import os

LINE = (
    "Your smart bulb, doorbell, and toothbrush all start screaming at "
    "midnight; I fake death so one of them can explain the buffering "
    "to you."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
