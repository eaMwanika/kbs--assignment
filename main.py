from knowledge_base import rules

def diagnose(symptoms):
    conclusions = []
    explanations = {}
    for condition, rule in rules.items():
        matched = [s for s in rule["IF"] if s in symptoms]
        missing = [s for s in rule["IF"] if s not in symptoms]
        if not missing:
            conclusions.append(rule["THEN"])
        explanations[condition] = {
            "Matched": matched,
            "Missing": missing,
            "Conclusion": rule["THEN"] if not missing else "Not enough evidence"
        }
    return conclusions, explanations

if __name__ == "__main__":
    user_input = input("Enter symptoms separated by commas: ").lower().split(",")
    conclusions, explanations = diagnose(user_input)
    print("Diagnosis:", conclusions)
    for cond, detail in explanations.items():
        print(f"\nCondition: {cond}")
        print("Matched:", detail["Matched"])
        print("Missing:", detail["Missing"])
        print("Conclusion:", detail["Conclusion"])
