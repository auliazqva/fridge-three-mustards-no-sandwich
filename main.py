# Three Mustards, No Sandwich — a make.fun program/v1 entry.
# Writes the fridge's one-line complaint to entry.txt, byte for byte,
# with no trailing newline. Gate: 1-280 Unicode code points, not blank.
# Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
import os

ENTRY = (
    "I'm stuck storing three mustards, two relishes, and a jar of capers "
    "for a man who has never once made a sandwich at home\u2014he just likes "
    "feeling like someone who might."
)

length = len(ENTRY)
assert 1 <= length <= 280, f"complaint is {length} characters, must be 1-280"
assert ENTRY.strip(), "complaint must not be only whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "complaint must be one line"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
target = os.path.join(out_dir, "entry.txt")
with open(target, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
with open(target, "r", encoding="utf-8", newline="") as f:
    assert f.read() == ENTRY, "written entry does not match the complaint"
print(f"wrote {length} characters to {target}")
print(f"preview: {ENTRY}")
