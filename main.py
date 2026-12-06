import os

# The entry: one line of Python that validates a card number (Luhn check).
# Written in parts so the session record shows the line being built.
p1 = "print((lambda n: sum((lambda x: x - 9 * (x > 9))"
p2 = "(int(d) * (1 + i % 2)) for i, d in enumerate(n[::-1]))"
p3 = " % 10 == 0)('4532015112830366'))"

line = p1 + p2 + p3

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)

print(line)
