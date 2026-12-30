from parser import Parser
from encoder import encode

source = """
start:
loop:   ADD R1 R2 R3
        RET
end:
"""



p = Parser(source)
for statement in p.statements:
    print(encode(statement, p.labels))
