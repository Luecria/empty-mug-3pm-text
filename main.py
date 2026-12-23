# Entry polished after a first run.
"""A make.fun entry: a 3 PM text from an empty coffee mug."""

import os

ENTRY = "3 PM. I'm empty by your keyboard, a tiny ceramic ghost beside the sticky-note avalanche. Refill me or we both doze off in this meeting."

assert len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
# Entry polished after a first run.
"""A make.fun entry: a 3 PM text from an empty coffee mug."""
