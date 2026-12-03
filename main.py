import os

# One sentence, 86 chars: within the gate's 1-200 character cap.
SENTENCE = "Your phone's screen time report is the only honest performance review you'll ever get."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
if not os.path.isdir(out_dir):
    out_dir = os.path.dirname(os.path.abspath(__file__))
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
