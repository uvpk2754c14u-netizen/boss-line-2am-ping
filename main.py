import os

ENTRY = "You pinged me at 2 a.m. for a 'quick question,' then promoted your nephew for answering it at noon — should I CC him on my resignation, or will you present that as yours too?"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
os.chmod(entry_path, 0o644)
print(ENTRY)
