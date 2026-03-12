# Word Frequency Analysis

Reads a `.txt` file and produces a report of the 10 most frequent words.

## How to run

1. Place a `.txt` file inside the `input/` folder

2. The report is written to `output/report.md`

The `input/` and `output/` directories are created automatically if they don't exist.

## Paradigm

The code follows a **structured programming** paradigm. Logic is organized into plain functions split across two files:

- `utils.py` — pure, stateless helper functions with no side effects
- `main.py` — orchestration: I/O, error handling, and calling utils

## Normalization rules

Before counting, each word is normalized:

1. **Lowercased** — `Hello` and `hello` are the same word
2. **Diacritics stripped** — `habló` becomes `hablo`, `comé` becomes `come`
3. **Non-alphanumeric characters removed** — punctuation, symbols, etc. are discarded

Tokens that are empty after normalization are ignored.

## Considerations

- **Large files:** The program reads the entire file into memory at once. This works well for typical text files, but for very large files (e.g. gigabytes) it could be a problem. In that scenario, a line-by-line streaming approach would be more appropriate to avoid high memory usage.
- **Hyphenated words:** The same concept written differently will be counted separately. `well-known` is one token and normalizes to `wellknown`, while `well known` (space-separated) is two tokens counted as `well` and `known` individually. Similarly, `it's` and `its` both normalize to `its` and get merged, even though they are distinct words. There is no way to reconcile these without making explicit decisions about how to handle punctuation within words.
- **Accent stripping (inverse problem):** Normalization can cause genuinely different words to merge into the same count. For example, `hablo` (present tense, "I speak") and `habló` (past tense, "he/she spoke") are different words that both normalize to `hablo`.

## Edge cases

| Situation                              | Behavior                                                                           |
|----------------------------------------|------------------------------------------------------------------------------------|
| No `.txt` file in `input/`             | Print error, exit                                                                  |
| More than one `.txt` file in `input/`  | Print warning listing all files, continue with only the first one (alphabetically) |
| Fewer than 10 unique words in the file | Report the top N words found and note that fewer than 10 unique words were present |
| File cannot be read                    | Print error, exit                                                                  |
