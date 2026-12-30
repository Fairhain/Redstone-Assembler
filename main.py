from parser import Parser
from encoder import encode

source = """
        LDI R1 3
loop:   SUBI R1 1
        BR NE loop    ; repeat until R1 is 0
end:    JMP end       ; stop here
"""



p = Parser(source)
for statement in p.statements:
    print(encode(statement, p.labels))
