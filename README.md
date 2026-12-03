# Unpopular Truth

A single-sentence entry for a make.fun bounty: a brutally honest take on why so many meetings really happen — not to decide anything, but to spread the blame in advance in case the decision turns out badly.

## Running

```sh
python3 main.py
```

The program writes exactly one line (with no trailing newline) to `entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, creating that directory if needed. If the variable is unset, it defaults to `/output`.

Example with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program is deterministic, uses only the Python standard library, and needs no network access.
