# Multi-File Log Analyzer & Report Generator
import random
from collections import Counter
from datetime import datetime, timedelta

random.seed(7)
LEVELS = ["INFO", "WARNING", "ERROR"]
MESSAGES = {
    "INFO": ["User login successful", "Request processed", "Cache refreshed", "Service started"],
    "WARNING": ["Disk usage high", "Slow response detected", "Retry attempt scheduled"],
    "ERROR": ["Database connection failed", "Timeout while processing request", "Null pointer exception"],
}

# 1) Generate server.log  (mode 'w')
start = datetime(2025, 1, 15, 9, 0, 0)
with open("server.log", "w") as f:
    for i in range(25):
        lvl = random.choices(LEVELS, weights=[6, 3, 2])[0]
        ts = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {lvl} {random.choice(MESSAGES[lvl])}\n")

# 2) Parse the log (mode 'r')
lines = words = chars = 0
levels = Counter()
word_freq = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        parts = line.split()
        words += len(parts)
        levels[parts[2]] += 1
        word_freq.update(w.lower() for w in parts[3:])      # message words only

top5 = word_freq.most_common(5)

# 3) Write report.txt (mode 'w')
with open("report.txt", "w") as r:
    r.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines     : {lines}\n")
    r.write(f"Total words     : {words}\n")
    r.write(f"Total characters: {chars}\n\nSeverity counts:\n")
    for lvl in LEVELS:
        r.write(f"  {lvl:<8}: {levels[lvl]}\n")
    r.write("\nTop 5 frequent words:\n")
    for w, c in top5:
        r.write(f"  {w:<12}{c}\n")

# 4) Append audit entry (mode 'a')
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open("report.txt").read())
print("Files created: server.log, report.txt, audit.txt")
