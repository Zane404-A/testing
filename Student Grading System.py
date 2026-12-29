def read_scores():
    text = input("Scores: ")
    parts = text.split()
    scores = []
    for p in parts:
        scores.append(float(p))
    return scores


def clean_name(raw):
    parts = raw.split()
    cleaned = " ".join(parts)
    cleaned = cleaned.title()
    return cleaned


def average(scores):
    if len(scores) == 0:
        return 0
    total = 0
    for score in scores:
        total += score
    return total / len(scores)


def get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    elif avg >= 50:
        return "E"
    else:
        return "F"


def make_report(name, avg, grade):
    return f"{name:<10}  {avg:>6.1f}       {grade}"


# Main program
count = int(input("How many students? "))
reports = []

for i in range(count):
    raw = input("Name: ")
    name = clean_name(raw)
    scores = read_scores()
    avg = average(scores)
    grade = get_grade(avg)
    line = make_report(name, avg, grade)
    reports.append(line)

print()
print("Name          Average    Grade")
for line in reports:
    print(line)
