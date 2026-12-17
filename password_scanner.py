import re
def find_password(code):
    findings = []

    pattern = r'password\s*=\s*["\'].*?["\']'

    matches = re.finditer(pattern, code)

    for match in matches:
        line_number = code[:match.start()].count("\n")

        findings.append(
            "Possible hardcoded password on line " + str(line_number)
        )

    return finding


test_code = """
username = "admin"
password = "secret123"
"""

results = find_password(test_code)

print("Security Scan Results:")

for issue in results:
    print(issue)
