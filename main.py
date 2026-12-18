import os

# Auto-reply from management. Management, as ever, is a cat.
# Urgent means the treat bag; everything else goes off the counter.
ENTRY = """I am currently asleep in a sunbeam and will not be reading this. If urgent, shake the treat bag; otherwise your message has been knocked off the counter."""
LIMIT = 200

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
