import os
import sys

from utils import count_words

INPUT_DIR = os.path.join(os.path.dirname(__file__), "input")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
REPORT_PATH = os.path.join(OUTPUT_DIR, "report.md")
TOP_N = 10


def ensure_dirs():
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def find_input_file():
    txt_files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".txt")]

    if not txt_files:
        print("Error: no .txt file found in input/")
        sys.exit(1)

    if len(txt_files) > 1:
        print(f"Warning: multiple .txt files found in input/: {', '.join(sorted(txt_files))}")
        print(f"Continuing with: {sorted(txt_files)[0]}")

    return os.path.join(INPUT_DIR, sorted(txt_files)[0])


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except OSError as e:
        print(f"Error: could not read file '{path}': {e}")
        sys.exit(1)


def write_report(top_words, total_unique):
    n = len(top_words)
    lines = ["# Word Frequency Report\n"]

    if n < TOP_N:
        lines.append(f"> Note: fewer than {TOP_N} unique words were found in the file ({total_unique} total).\n")

    lines.append(f"## Top {n} most frequent words\n")
    lines.append("| Rank | Word | Frequency |")
    lines.append("|------|------|-----------|")

    for rank, (word, freq) in enumerate(top_words, start=1):
        lines.append(f"| {rank:>4} | {word:<20} | {freq:>9} |")

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    ensure_dirs()

    input_path = find_input_file()
    print(f"Processing: {input_path}")

    text = read_file(input_path)
    counts = count_words(text)

    if not counts:
        print("Error: no words found in the file after normalization.")
        sys.exit(1)

    n = min(TOP_N, len(counts))
    top_words = counts.most_common(n)

    write_report(top_words, len(counts))
    print(f"Report written to: {REPORT_PATH}")


if __name__ == "__main__":
    main()
