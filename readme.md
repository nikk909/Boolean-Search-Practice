# Boolean Search Practice Project

This is a small practice project for my Information Retrieval Methods course in my master's program.

It is a simple Boolean search demo. The idea is to improve a basic `grep`-style search, especially for cases where `grep` cannot conveniently deal with `not`.

This project supports:
- `and`
- whitespace as `and`
- `or`
- `-term` as `not`

This is only a simple practice attempt and does not include operator precedence such as parentheses `()`.

## Command-Line Usage

This is a command-line project.

Please put your own `.txt`, `.md`, or `.csv` files into your source folder at `~/docs` before running the script.

Example Run:

```bash
python D:\absolute\project\path\boolean_search.py "apple and banana or -dog fish"
```

## Supported Format

```text
Supported: a and b or c -d
```

## Docs Preview

```text
--- doc1.txt ---
apple banana cat
--- doc2.txt ---
banana dog egg
--- doc3.txt ---
cat fish grape
```

## Example Output

```text
Indexing folder: C:\Users\yingh\docs
Searching query: apple and banana or -dog fish

=== Matching documents ===
- doc1.txt
- doc3.txt
```