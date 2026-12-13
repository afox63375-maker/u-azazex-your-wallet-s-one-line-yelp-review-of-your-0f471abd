"""A worn-out wallet leaves its owner a one-line Yelp review."""

import os

REVIEW = (
    "★★☆☆☆ Warm service, literally in his back pocket, until 1:47 a.m.: "
    "an $89 sword-shaped umbrella and $14.99/month cloud storage "
    "for 4,000 photos of me when I was full."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
