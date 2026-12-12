"""Write the one-line Yelp review from inside the noodle packet."""

import os

ENTRY = (
    "Two stars: at 2:07 you cracked an egg into me and logged us "
    "both as 'protein' in your fitness app — I'm 380 calories of "
    "evidence that the app is lying for you."
)


def main():
    # The judge reads entry.txt from the output dir the harness provides.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
