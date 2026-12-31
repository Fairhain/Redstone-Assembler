from parser import Parser
from encoder import encode
import sys


file = open(sys.argv[1])
source = file.read()
file.close()


try:
    p = Parser(source)

except ValueError as e:
    print(f"Error: {e}")
    sys.exit(1)
output = []
try:
    for statement in p.statements:
        output.append(encode(statement, p.labels))
    print("\n".join(output))
    sys.exit(0)
except ValueError as e:
    i = statement[0]
    print(f"Error on line {i}: {e}")
    sys.exit(1)
