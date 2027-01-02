
from isa import PSEUDO


class Parser:

    def __init__(self, source: str):
        self.source = source
        self.statements = []
        self.labels = {}
        self.lines = []
        self.parse()

    def parse(self):
        opcount = 0
        for line, text in enumerate(self.source.splitlines(), start=1):
            original_text = text
            text = text.upper()
            text = text.split(";", 1)[0]
            text = text.strip()
            text = text.split(None, 1)
            if not text:
                continue
            name = text[0]
            if name.endswith(":"):
                if self.labels.get(name[:-1]) is not None:
                    raise ValueError(f"Duplicate label: {name[:-1]} on line {line}")
                self.labels[name[:-1]] = opcount
            
                if len(text) > 1:
                    text = text[1].split(None, 1)
                    name = text[0]
                else: 
                    continue
            

            operands = text[1].split(None) if len(text) > 1 else []

            if name in PSEUDO:
                pseudo = PSEUDO[name]
                if len(operands) != pseudo[0]:
                    raise ValueError(f"Invalid number of operands for {name} on line {line}")
                expanded = [statement.format(*operands) for statement in pseudo[1]]
                for statement in expanded:
                    self.statements.append((line, statement.split(None, 1)[0], statement.split(None, 1)[1].split(None) if len(statement.split(None, 1)) > 1 else []))
                    self.lines.append(original_text)
                    opcount += 1
                continue


            self.lines.append(original_text)
            self.statements.append((line, name, operands))
            opcount += 1
        if opcount > 64:
            raise ValueError("Source code must have between 1 and 64 instructions")



            
