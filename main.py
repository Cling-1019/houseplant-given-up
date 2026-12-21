import os

# A houseplant files for divorce from the watering schedule. One line, at most 160 characters.
LINE = "Water me, don't water me — I've stopped keeping score; the windowsill and I are just roommates who stopped speaking."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
