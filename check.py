import csv

INPUTS = ["reset", "enable", "input_a", "input_b"]

def logic(row):
    for name in INPUTS:
        value = (row[name] or "").strip()
        if value == "":
            return "ERROR: missing " + name
        if value not in ("0", "1"):
            return "ERROR: invalid " + name
    reset, enable, a, b = (int(row[n]) for n in INPUTS)
    return str(int(not reset and enable and a and b))

# 1. Truth table from the practice data
rows = list(csv.DictReader(open("practice-data.csv")))
matches = 0
with open("truth-table.csv", "w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["case_id"] + INPUTS + ["expected_output", "observed_output", "result"])
    for r in rows:
        seen = logic(r)
        ok = seen == r["expected_output"]
        matches += ok
        out.writerow([r["case_id"]] + [r[n] for n in INPUTS] + [r["expected_output"], seen, "PASS" if ok else "FAIL"])
print(f"Practice data: {matches}/{len(rows)} match")

# 2. Three validation cases (inputs are reset, enable, input_a, input_b)
tests = [
    ("T01", "Normal input", ["0", "1", "1", "1"], "1"),
    ("T02", "Missing or empty input", ["0", "1", "1", ""], "ERROR: missing input_b"),
    ("T03", "Constraint violation", ["0", "1", "2", "1"], "ERROR: invalid input_a"),
]
with open("validation-results.csv", "w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    for tid, name, values, expected in tests:
        seen = logic(dict(zip(INPUTS, values)))
        result = "PASS" if seen == expected else "FAIL"
        out.writerow([tid, name, expected, seen, result, "run-log screenshot"])
        print(tid, name, values, "expected:", expected, "| observed:", seen, "|", result)
