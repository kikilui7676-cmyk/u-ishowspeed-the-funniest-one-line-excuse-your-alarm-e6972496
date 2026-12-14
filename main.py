"""One-line excuse from an alarm clock that chose loyalty over duty."""

import os

LINE = (
    'I rang at 7:00, you snoozed me twice, whispered "Tell my boss I died," '
    "then threw me into yesterday's gym socks — so, loyal to the end, "
    "I let you rest in peace until noon."
)


def main():
    assert len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
