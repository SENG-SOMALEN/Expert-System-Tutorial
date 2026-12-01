import json
from pathlib import Path

def match_rule(rule, facts):
    conditions = rule.get("conditions")
    if not conditions:
        raise ValueError("Empty conditions are not allowed")

    missing = []
    for key, expected in conditions.items():
        if key not in facts or facts[key] is None:
            missing.append(key)
        elif facts[key] != expected:
            return "no_match", []
    if missing:
        return "unknown", missing

    return "match", []


path = Path(__file__).with_name("rules.json")

with path.open(encoding="utf-8") as rule_file:
    rules = json.load(rule_file)

if not isinstance(rules, list) or not rules:
    raise ValueError("Expected a non-empty rule list")

rule = rules[0]

facts = {
    "exercise_id": "AGE_NEXT",
    "error_type": "TypeError",
    "operation": "add",
    "left_type": "str",
    "right_type": "int",
    "goal": "next_age"
}

status, missing = match_rule(rule, facts)

print(rule["rule_id"], rule["status"], status)

if status == "match":
    result = rule["conclusion"]
    print(result["diagnosis"])
    print(result["hints"][0])
elif status == "unknown":
    print("Need evidence:", ",".join(missing))
else:
    print("R01 does not apply to this case.")



