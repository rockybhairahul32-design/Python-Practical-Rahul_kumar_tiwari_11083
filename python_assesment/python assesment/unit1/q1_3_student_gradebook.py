# Immutable Student Gradebook Analytics (nested tuples)

def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"


n = int(input("Number of students: "))
students = ()                                   # tuple of (roll_no, name, (m1..m4))
for i in range(n):
    print(f"\n--- Student {i + 1} ---")
    roll = int(input("Roll no: "))
    name = input("Name: ").strip()
    marks = tuple(float(input(f"Marks in subject {j + 1} (0-100): ")) for j in range(4))
    students += ((roll, name, marks),)

results = ()                                    # (roll, name, total, pct, grade, passed_all)
for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results += ((roll, name, total, pct, grade(pct), passed_all),)

print("\n" + "=" * 62)
print(f"{'Roll':<6}{'Name':<15}{'Total':>8}{'Pct':>8}{'Grade':>8}{'Pass All':>10}")
print("-" * 62)
for roll, name, total, pct, g, ok in results:
    print(f"{roll:<6}{name:<15}{total:>8.1f}{pct:>7.2f}%{g:>8}{'Yes' if ok else 'No':>10}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass topper : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.2f}%)")

subject_marks = tuple(zip(*(s[2] for s in students)))
for idx, col in enumerate(subject_marks, 1):
    print(f"Subject {idx} average: {sum(col) / len(col):.2f}")

print("Students passing all subjects:", sum(1 for r in results if r[5]))
ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("Ranked list:", ranked)
