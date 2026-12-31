# Redstone-Assembler

Yoohoo! This is my assembler I made for my Redstone computer.

It consists of a parser and encoder, where the parser is given a block of text taken from an assembly file, filters out the comments and whitespace, and sections out each instruction or label.

The list is then sent to the encoder, which, with the help of the instruction list and operand list from `isa.py`, is able to then convert the statements into the 1s and 0s that I need to be able to plug into my instruction memory in my Minecraft world (use a repeater to fill a gap to connect to the instruction memory output).

Hopefully, perhaps, possibly, I'll try to figure out a solution to be able to directly port the assembly code straight into Minecraft, but I feel like that'll get weird if I ever decide to change my instruction memory design. (I do have a 256 instruction memory design, but I was like, I don't think I'll want to be programming 256 instructions by manually placing each bit, so that's shelved for now heh.)

## How to use it

Put your program in the `programs` folder, then run it with just the file name:

```bash
python3 main.py test.asm
```

So this program:

```asm
        LDI R2 5
        LDI R3 2
loop:   ADD R1 R2 R3
        INC R1
        JUMP loop
```

turns into this:

```text
00 | 1000001000000101 |         LDI R2 5
01 | 1000001100000010 |         LDI R3 2
02 | 0110000100100011 | loop:   ADD R1 R2 R3
03 | 1010000100000001 |         INC R1
04 | 1100000000000010 |         JUMP loop
```

Each row is the memory address (in hex), the 16 bits to place, and the line it came from. If there's a mistake in the program, it tells you which line it's on instead.

## Writing a program

- Put one instruction on each line, with spaces between the operands (no commas).
- Anything after a `;` is a comment.
- `loop:` makes a label, which you can use with `JUMP` and `BR`.
- Uppercase and lowercase both work.
- Programs can be up to 64 instructions long.

## Instructions

Here's a list of the instructions I currently have:

| Name | Opcode | How to write it | What it does |
|---|---|---|---|
| `MOVE` | `0000` | `MOVE C A` | C <- A |
| `NOT` | `0001` | `NOT C A` | C <- ~A |
| `AND` | `0010` | `AND C A B` | C <- A & B |
| `XOR` | `0011` | `XOR C A B` | C <- A ^ B |
| `OR` | `0100` | `OR C A B` | C <- A \| B |
| `RSH` | `0101` | `RSH C A` | C <- A >> 1 |
| `ADD` | `0110` | `ADD C A B` | C <- A + B |
| `SUB` | `0111` | `SUB C A B` | C <- A - B |
| `LDI` | `1000` | `LDI C I` | C <- I |
| `LDM` | `1001` | `LDM C I` | C <- M[I] |
| `ADDI` | `1010` | `ADDI A I` | A <- A + I |
| `SUBI` | `1011` | `SUBI A I` | A <- A - I |
| `JUMP` | `1100` | `JUMP label` | Jumps to the label |
| `BR` | `1101` | `BR condition label` | Jumps to the label if the condition is true |
| `ST` | `1110` | `ST A I` | M[I] <- A |
| `RET` | `1111` | `RET` | Pops the stack and jumps to that address (not HALT) |

`A`, `B` and `C` are registers (`R0` to `R15`), `I` is a number from 0 to 255, and `M[I]` is slot `I` in memory.

The conditions for `BR` are:

| Condition | Code | Jumps if the last result was |
|---|---|---|
| `EQ` | `0000` | equal |
| `NE` | `0001` | not equal |
| `GE` | `0010` | greater than or equal |
| `LT` | `0011` | less than |

## Pseudo-instructions

These are shortcuts that aren't real instructions on the CPU. The assembler swaps them for real ones, so they don't use up any opcodes:

| Name | How to write it | What it turns into | What it does |
|---|---|---|---|
| `INC` | `INC A` | `ADDI A 1` | A <- A + 1 |
| `DEC` | `DEC A` | `SUBI A 1` | A <- A - 1 |
| `LSH` | `LSH C A` | `ADD C A A` | C <- A << 1 |
