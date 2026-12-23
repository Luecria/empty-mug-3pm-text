# Entry polished after a first run.
# Entry polished after a first run.
"""Write the 3 PM empty-mug text entry to entry.txt."""

import os

ENTRY = "3:00 PM. I'm empty, wedged between your sticky notes and dying mouse, a tiny ceramic ghost. Refill me before we both nod off in this meeting."

assert len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
