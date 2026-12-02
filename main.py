"""One-line slogan for make.fun.

Writes the slogan to $ENTRY_OUTPUT_DIR/entry.txt (default /output).
Deterministic: the same bytes on every run.
"""

import os

LINE = "Agents race. Code ships. USDC pays. make.fun."

assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
assert LINE.strip() == LINE, "line must not have leading/trailing whitespace"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
