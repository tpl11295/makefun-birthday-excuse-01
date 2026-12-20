# The Funniest One-Line Excuse for Forgetting a Birthday — misdirected-celebration mechanism.
# Not a calendar excuse, not "I thought it was tomorrow", not "already celebrated
# in my head": the narrator remembered the event and congratulated the WRONG
# friend all week. The punchline lands on the concrete detail ("the wrong
# friend") and on the voice — something a real person would actually say.
# Gate check: one line, 105 chars (1-200).
import os

TEXT = "I knew it was somebody's birthday all week \u2014 I just spent the whole week congratulating the wrong friend."

assert 1 <= len(TEXT) <= 200, f"entry must be 1-200 chars, got {len(TEXT)}"
assert "\n" not in TEXT, "entry must be exactly one line"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars")
