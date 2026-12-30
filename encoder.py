from isa import INSTRUCTIONS, WIDTHS, BRANCHES

def operand_value(type, text, label):
    if type == "reg":
        return int(text[1:])
    elif type == "imm":
        return int(text)
    elif type == "address":
        return int(label[text])
    elif type == "brnch":
        return BRANCHES[text]
    else:
        raise ValueError(f"Unknown operand type: {type}")

def encode(statement, label):
    line, name, operands = statement
    opcode, operand_types = INSTRUCTIONS[name]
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