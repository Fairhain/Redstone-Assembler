from parser import Parser

source = """
start:
loop:   ADD R1 R2 R3
        RET
end:
"""
p = Parser(source)
print(p.statements)
print(p.labels)