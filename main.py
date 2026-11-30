"""The Funniest Deadline Excuse — one line, at most 120 characters.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
with no trailing newline, and prints it to stdout.
"""

import os

EXCUSE = (
    "My toddler renamed my file 'poop', so I spent the morning "
    "looking for a document that doesn't exist anymore."
)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
# The sealed scorer only accepts 1-120 characters; fail loudly rather
# than silently shipping an invalid entry.
if not 1 <= len(EXCUSE) <= 120:
    raise SystemExit(f"excuse is {len(EXCUSE)} characters, must be 1-120")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(EXCUSE)
print(EXCUSE)
