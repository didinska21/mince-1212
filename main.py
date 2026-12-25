import os

LINE = (
    "Leftovers protocol: unattended food expires at dawn, so at 06:12 "
    "I expired the last mince pie. The children were asleep. Sorry. Excellent."
)

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE and "\r" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
print(len(LINE))
