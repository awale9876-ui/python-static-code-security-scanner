import ast
def find_eval(code):
    findings = []
    tree = ast.parse(code)

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "eval":
                findings.append("possible unsafe use of eval () on the line " + str(node.lineno))

    return findings
test_code = """
user_input = input("Enter something: ")
result = eval(user_input)
"""

results = find_eval(test_code)

print("Security Scan Results:")

for issue in results:
    print(issue)
    