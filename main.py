import os

# One-line prediction for the "Your Job in 2027" bounty.
PREDICTION = (
    "By 2027, a radiologist signs off on 900 AI scans a shift \u2014 until "
    "a malpractice lawyer subpoenas her 4-second audit log over a missed tumor."
)

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PREDICTION)
    print(PREDICTION)

if __name__ == "__main__":
    main()
