WIDTHS = {
    "reg": 4,
    "imm": 8,
    "gap": 1,
    "gap2": 2,
    "gap4": 4,
    "gap6": 6,
    "gap8": 8,
    "brnch": 4,
    "address": 8,
}

INSTRUCTIONS = {
    "MOVE": (0b0000, ["reg", "reg", "gap4"]),
    "NOT": (0b0001, ["reg", "reg", "gap4"]),
    "AND": (0b0010, ["reg", "reg", "reg"]),
    "XOR": (0b0011, ["reg", "reg", "reg"]),
    "OR": (0b0100, ["reg", "reg", "reg"]),
    "RSH": (0b0101, ["reg", "reg", "gap4"]),
    "ADD": (0b0110, ["reg", "reg", "reg"]),
    "SUB": (0b0111, ["reg", "reg", "reg"]),
    "LDI": (0b1000, ["reg", "imm"]),
    "LDM": (0b1001, ["reg", "imm"]),
    "ADDI": (0b1010, ["reg", "imm"]),
    "SUBI": (0b1011, ["reg", "imm"]),
    "JUMP": (0b1100, ["gap4", "address"]),
    "BR": (0b1101, ["brnch", "address"]),
    "ST": (0b1110, ["reg", "imm"]),
    "RET": (0b1111, ["gap6", "gap6"])
}

PSEUDO = {
    "INC": (1, ["ADDI {0} 1"]),
    "DEC": (1, ["SUBI {0} 1"]),
    "LSH": (2, ["ADD {0} {1} {1}"]),
}

BRANCHES = {
    "EQ": 0b0000,
    "NE": 0b0001,
    "GE": 0b0010,
    "LT": 0b0011
}