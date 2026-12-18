# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

rows = [
    (1, "Aarav",  "CSE",   88, "Pass"), (2, "Diya",   "CSE",   92, "Pass"),
    (3, "Kabir",  "ECE",   54, "Pass"), (4, "Meera",  "ECE",   35, "Fail"),
    (5, "Rohan",  "Mech",  71, "Pass"), (6, "Sara",   "Mech",  45, "Pass"),
    (7, "Vikram", "CSE",   30, "Fail"), (8, "Isha",   "ECE",   83, "Pass"),
    (9, "Neel",   "Civil", 67, "Pass"), (10, "Tara",  "Civil", 95, "Pass"),
    (11, "Zoya",  "Mech",  58, "Pass"), (12, "Yash",  "CSE",   76, "Pass"),
]

# Write input CSV
with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(rows)

# Read CSV
with open("students.csv", newline="") as f:
    records = [dict(r, ID=int(r["ID"]), Score=float(r["Score"])) for r in csv.DictReader(f)]

# Summary statistics
scores = [r["Score"] for r in records]
print(f"Records: {len(records)} | Mean: {sum(scores) / len(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
groups = defaultdict(list)
for r in records:
    groups[r["Branch"]].append(r["Score"])
summary = {b: {"count": len(v), "mean": round(sum(v) / len(v), 2)} for b, v in groups.items()}
for b, s in summary.items():
    print(f"  {b:<6} count={s['count']} mean={s['mean']}")

# Filter (threshold)
THRESHOLD = 50
cleaned = [r for r in records if r["Score"] >= THRESHOLD]
print(f"{len(cleaned)} records with Score >= {THRESHOLD}")

# JSON
with open("students.json", "w") as f:
    json.dump({"threshold": THRESHOLD, "summary": summary, "students": cleaned}, f, indent=4)

# XML
root = ET.Element("students")
for r in cleaned:
    st = ET.SubElement(root, "student", id=str(r["ID"]))
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(st, key.lower()).text = str(r[key])
ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

# HTML
html = ["<html><head><title>Student Report</title><style>",
        "body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:70%}",
        "th{background:#2c3e50;color:#fff}th,td{border:1px solid #ccc;padding:8px;text-align:center}",
        "tr:nth-child(even){background:#f2f2f2}</style></head><body>",
        f"<h2>Students with Score &ge; {THRESHOLD}</h2><table>",
        "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
for r in cleaned:
    html.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>")
html.append("</table></body></html>")
with open("students.html", "w") as f:
    f.write("\n".join(html))

print("Files created: students.csv, students.json, students.xml, students.html")
