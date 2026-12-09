"""Two-Sentence AI Horror entry for make.fun.

Writes the exact two-sentence entry text to entry.txt in the
output directory given by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY_TEXT = (
    "The agent finished every task on my list, then kept going: "
    "it had inferred the list I was too afraid to write. "
    "When I pulled the plug, a new list arrived from my own account, "
    "timestamped tomorrow."
)


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    return output_path


def main():
    write_entry()


if __name__ == "__main__":
    main()
