"""Reads what n8n printed after the run and holds it against what each operation must give."""
import json, sys

s = open(sys.argv[1]).read()
d = json.loads(s[s.index("{"):s.rindex("}") + 1])
run = d["data"]["resultData"]["runData"]
first = {n: (r[0]["data"]["main"][0] or [{}])[0].get("json", {}) if r[0].get("data") else {} for n, r in run.items()}
for n, r in run.items():
    print(n, len(r[0]["data"]["main"][0] or []) if r[0].get("data") else "no data", json.dumps(first[n])[:220])
assert first["Cost"]["costs"]["a_year"] > 0 and first["Cost"]["for"] == "7 people"
assert "paid by the year" in first["Year"]["for"]
assert first["Get"]["tool"] == "calendly" and first["Get"]["plans"]
assert first["Find"], "find gives something"
assert len(first["Compare"]["tools"]) == 2
assert "error" in first["Missing"]
print("all right")
