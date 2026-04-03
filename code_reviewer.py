import re


def review_code(code):
    issues = []

    # Syntax check
    try:
        compile(code, "<string>", "exec")
    except SyntaxError as e:
        issues.append(f"Syntax Error: {e}")

    # Common mistakes
    if "=" in code and "==" not in code and "if" in code:
        issues.append("Possible mistake: use '==' for comparison instead of '='")

    if "==" in code and "if" not in code:
        issues.append("Logical issue: '==' used without condition")

    if "(" in code and ")" not in code:
        issues.append("Missing closing parenthesis")

    return issues


def suggest_improvement(code):
    suggestions = []

    if "for" in code:
        suggestions.append("Consider optimizing loop if large data")

    if "print" in code:
        suggestions.append("Avoid excessive print statements in production")

    if len(code) > 200:
        suggestions.append("Code is long, consider modularization")

    return suggestions


# Input
print("Paste your code (type END to finish):")

lines = []
while True:
    line = input()
    if line == "END":
        break
    lines.append(line)

code_input = "\n".join(lines)

# Process
issues = review_code(code_input)
suggestions = suggest_improvement(code_input)

# Output
print("\n===== Code Review Result =====")

if issues:
    print("\nIssues Found:")
    for i in issues:
        print("-", i)
else:
    print("No major issues detected")

if suggestions:
    print("\nSuggestions:")
    for s in suggestions:
        print("-", s)