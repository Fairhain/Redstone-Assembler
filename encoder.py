from isa import INSTRUCTIONS, WIDTHS, BRANCHES

def operand_value(type, text, label):
    if type == "reg":
        if not text.startswith("R"):
            raise ValueError(f"Invalid register operand: {text}")
        elif not text[1:].isdigit():
            raise ValueError(f"Invalid register operand: {text}")
        elif int(text[1:]) >= 16 or int(text[1:]) < 0:
            raise ValueError(f"Invalid register operand: {text}")
        return int(text[1:])
    elif type == "imm":
        if not text.isdigit():
            raise ValueError(f"Invalid immediate operand: {text}")
        if int(text) >= 256 or int(text) < 0:
            raise ValueError(f"Invalid immediate operand: {text}")
        return int(text)
    elif type == "address":
        if text not in label:
            raise ValueError(f"Unknown label: {text}")
        return int(label[text])
    elif type == "brnch":
        if text not in BRANCHES:
            raise ValueError(f"Unknown branch operand: {text}")
        return BRANCHES[text]
    else:
        raise ValueError(f"Unknown operand type: {type}")

def encode(statement, label):
    line, name, operands = statement
    if name not in INSTRUCTIONS:
        raise ValueError(f"Unknown instruction: {name}")

    opcode, operand_types = INSTRUCTIONS[name]

    if len(operands) != sum(1 for t in operand_types if not t.startswith("gap")):
        raise ValueError(f"Incorrect number of operands for instruction {name}")

    bits = bin(opcode)[2:].zfill(4)
    text_index = 0
    for operand_type in operand_types:
        if operand_type.startswith("gap"):
            bits += "0" * WIDTHS[operand_type]
        else:
            value = operand_value(operand_type, operands[text_index], label)
            bits += bin(value)[2:].zfill(WIDTHS[operand_type])
            text_index += 1
    if len(bits) != 16:
        raise ValueError(f"Encoded instruction has incorrect length: {bits}")
    return bits