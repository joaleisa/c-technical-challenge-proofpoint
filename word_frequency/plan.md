# Implementation Plan: Word Frequency Analysis

## Step 1 — Project scaffold

- Create `word_frequency/` directory (already exists)
- Create empty `input/` and `output/` subdirectories (`.gitkeep` to track in git)

## Step 2 — `utils.py`

Pure, stateless helper functions:

- `normalize_word(word: str) -> str`
  - Lowercase the word
  - Strip diacritics using `unicodedata.normalize("NFD", ...)` + filter out combining characters (`unicodedata.category(c) == "Mn"`)
  - Remove all non-alphanumeric characters with `re.sub`
  - Return the cleaned string (may be empty)

- `count_words(text: str) -> Counter`
  - Split text by whitespace
  - Normalize each token via `normalize_word`
  - Discard empty strings
  - Return a `Counter` of the remaining words

## Step 3 — `main.py`

Orchestration logic:

1. Ensure `input/` and `output/` directories exist (create if missing)
2. List all `.txt` files in `input/`
3. Handle edge cases:
   - Zero files → print error, exit with code 1
   - More than one file → print warning listing all found, continue with the first
4. Read the selected file
5. Call `count_words` from `utils.py`
6. Compute N = min(10, number of unique words)
7. Get top N via `counter.most_common(N)`
8. Write `output/report.md`:
   - Ranked list of top N words with frequencies
   - If N < 10, append a note that fewer than 10 unique words were found
9. Print status to stdout: file processed + report location

## Step 4 — `README.md`

Document:
- Purpose of the program
- How to run it (place a `.txt` file in `input/`, run `python main.py`)
- Paradigm: structured programming, no OOP — logic lives in plain functions, no classes
- Normalization rules: lowercasing, accent stripping, punctuation removal
- Edge case behavior: no file, multiple files, fewer than 10 unique words
