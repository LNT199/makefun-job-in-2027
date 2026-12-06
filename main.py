"""One-line prediction for make.fun: a radiologist's job in 2027.

Writes the entry line to entry.txt inside the output directory and
prints it to stdout.
"""

import os

def build_entry():
    setup = "By 2027, a radiologist signs 900 AI scans a shift"
    twist = (
        "until a lawyer subpoenas her 4-second audit log "
        "over the tumor the AI missed."
    )
    return setup + " — " + twist


ENTRY = build_entry()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
