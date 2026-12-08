"""One Bold Line: Crypto and AI Predictions for 2027.

Written to /output/entry.txt. One text, 1-200 characters, a
single sharp statement.

The line won a 6-variant blind pairwise bracket run for this
bounty (variants and bracket in this repo's STRATEGY.md). The
winner study for this series said the top lines fuse a concrete
crypto x AI mechanism with an exact price, in the 152-165 byte
band: agents borrowing, hedging and settling around the clock,
$1.2 trillion of machine volume, Bitcoin through $300,000.
"""

import os

LINE = (
    "2027's defining trade: AI agents borrow, hedge and settle "
    "in crypto around the clock — $1.2 trillion of machine "
    "volume carries Bitcoin past $300,000."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert LINE.encode("utf-8"), "must be valid UTF-8"
assert LINE.strip(), "must not be only white space"

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
target = os.path.join(OUT, "entry.txt")
with open(target, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(target, 0o644)
print(f"wrote line ({len(LINE)} chars)")
