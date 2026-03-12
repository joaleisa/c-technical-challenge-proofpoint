# Spec: Word Frequency Analysis

## File Structure

```
word_frequency/
├── main.py
├── utils.py
├── input/          # created if it doesn't exist
└── output/         # created if it doesn't exist
```

## Input

- The program reads the single `.txt` file found in `input/`
- If `input/` contains **no `.txt` files** → print error to stdout, exit
- If `input/` contains **more than one `.txt` file** → print warning to stdout (listing all found), then continue with the first one encountered

## Processing

1. Read the file as text
2. Split into tokens by whitespace
3. **Normalize** each token:
   - Lowercase
   - Strip diacritics/accents (e.g. `habló → hablo`, `comé → come`)
   - Remove all non-alphanumeric characters
4. Discard tokens that are empty after normalization
5. Count occurrences of each normalized word
6. Take the top N most frequent words (N = min(10, unique word count))

## Output — `output/report.md`

- Ranked list of top N words with their frequency, e.g.:
  ```
   1. the          → 42
   2. and          → 31
  ```
- If N < 10, include a note that fewer than 10 unique words were found in the file

## Stdout

Status and diagnostic messages only:

- Which file was processed
- Where the report was written
- Warnings (multiple files found, listing all of them)
- Errors (no `.txt` file found, unreadable file)

## README

- Explains the structured (non-OOP) paradigm used
- Documents the normalization rules (case, punctuation, diacritics)
- Documents edge case behavior (missing file, multiple files, fewer than 10 words)
