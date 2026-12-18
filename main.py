import os
import pathlib

# Verbatim text constant
TEXT = "Deadline: stop crying, start clocking in. Type your delay and Deadline drafts a one-line excuse that saves face before your boss replies.\n- Pick your lane: humble, witty, or deadpan\n- Paste the text straight into iMessage or Slack\n- Archive every send so you never double-dip\nExample: \"My coffee maker filed a mistrial, so I am arriving late.\"\nDownload Deadline and turn a crisis into a shrug."

# Build content with a single trailing newline
content = TEXT + "\n"

# Validate length and non-whitespace
if not (1 <= len(content) <= 500 and content.strip()):
    raise ValueError("invalid content")

# Decide output directory
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
pathlib.Path(out_dir).mkdir(parents=True, exist_ok=True)

# Write primary output
primary = pathlib.Path(out_dir) / ("entry" + ".txt")
primary.write_bytes(content.encode("utf-8"))

# Best-effort write to /output when different
if os.path.realpath(primary) != os.path.realpath("/output/entry.txt"):
    try:
        pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
        (pathlib.Path("/output") / "entry.txt").write_bytes(content.encode("utf-8"))
    except Exception:
        pass

# Report
print(str(primary))
print(len(content))
