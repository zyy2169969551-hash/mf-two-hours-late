import os

LINE = "So sorry, my alarm went off, I negotiated with it like a hostage, and somehow I'm the one who got released two hours late."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
