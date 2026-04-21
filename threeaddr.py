import re

def precedence(op):
    return 2 if op in '*/' else 1 if op in '+-' else 0

expr = input("Enter expression: ")

tokens = re.findall(r'[A-Za-z0-9]+|[+\-*/()]', expr)

stack = []
postfix = []

for token in tokens:
    if token.isalnum():
        postfix.append(token)
    elif token == '(':
        stack.append(token)
    elif token == ')':
        while stack[-1] != '(':
            postfix.append(stack.pop())
        stack.pop()
    else:
        while stack and precedence(stack[-1]) >= precedence(token):
            postfix.append(stack.pop())
        stack.append(token)

while stack:
    postfix.append(stack.pop())

stack = []
temp = 1
tac = []

for token in postfix:
    if token.isalnum():
        stack.append(token)
    else:
        op2 = stack.pop()
        op1 = stack.pop()
        t = f"t{temp}"
        tac.append(f"{t} = {op1} {token} {op2}")
        stack.append(t)
        temp += 1

print("\nThree Address Code:")
for line in tac:
    print(line)