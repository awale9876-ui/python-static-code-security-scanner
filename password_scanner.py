import re
def find_password(code):
    findings = []

    pattern = r'password\s*=\s*["\'].*?["\']'

    matches = re.finditer(pattern, code, re.IGNORECASE)

    for match in matches:
        line_number = code[:match.start()].count("\n") + 1

        findings.append(
            "Possible hardcoded password on line " + str(line_number)
        )

    return findings

test_code = """
username = "admin"
password = "secret123"
email = "test@gmail.com"
"""

results = find_password(test_code)

print("Security Scan Results:")

if results:
    for issue in results:
        print(issue)
else:
    print("No potential hardcoded passwords found.")
