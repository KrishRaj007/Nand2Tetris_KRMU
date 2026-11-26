import sys
import os
import re

SYMBOL_PATTERN = re.compile(r"^[a-zA-Z_.$:][a-zA-Z0-9_.$:]*$")

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}
for i in range(16):
    PREDEFINED[f"R{i}"] = i

COMP_CODES = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101",
    "!A": "0110001", "-D": "0001111", "-A": "0110011",
    "D+1": "0011111", "A+1": "0110111", "D-1": "0001110",
    "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011",
    "M+1": "1110111", "M-1": "1110010", "D+M": "1000010",
    "D-M": "1010011", "M-D": "1000111", "D&M": "1000000",
    "D|M": "1010101"
}

DEST_CODES = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}

JUMP_CODES = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}

def strip_line(line):
    return "".join(line.split("//")[0].split())

def parse_c(instruction):
    dest = ""
    jump = ""
    comp = instruction

    if "=" in comp:
        dest, comp = comp.split("=", 1)
    if ";" in comp:
        comp, jump = comp.split(";", 1)

    c_bits = COMP_CODES.get(comp, "0000000")
    d_bits = DEST_CODES.get(dest, "000")
    j_bits = JUMP_CODES.get(jump, "000")

    return "111" + c_bits + d_bits + j_bits

def assemble(filepath):
    with open(filepath, "r") as f:
        raw_lines = f.readlines()

    symbols = dict(PREDEFINED)
    user_symbols = {}
    code_lines = []
    rom_addr = 0

    for raw in raw_lines:
        line = strip_line(raw)
        if not line:
            continue
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            symbols[label] = rom_addr
            user_symbols[label] = rom_addr
        else:
            code_lines.append(line)
            rom_addr += 1

    binary_output = []
    ram_alloc = 16

    for line in code_lines:
        if line.startswith("@"):
            target = line[1:]
            if target.isdigit():
                address = int(target)
            else:
                if target not in symbols:
                    symbols[target] = ram_alloc
                    user_symbols[target] = ram_alloc
                    ram_alloc += 1
                address = symbols[target]
            binary_output.append(format(address, "016b"))
        else:
            binary_output.append(parse_c(line))

    out_file = os.path.splitext(filepath)[0] + ".hack"
    with open(out_file, "w") as f:
        f.write("\n".join(binary_output) + "\n")

    symbols_file = os.path.join(os.path.dirname(filepath) or ".", "symbols.txt")
    with open(symbols_file, "w") as f:
        for sym, addr in user_symbols.items():
            f.write(f"{sym} {addr}\n")

    return out_file, symbols_file

def main():
    if len(sys.argv) < 2:
        print("Usage: python assembler.py <file.asm>")
        sys.exit(1)

    src = sys.argv[1]
    out, sym = assemble(src)
    print(f"Generated {out}")
    print(f"Saved {sym}")

if __name__ == "__main__":
    main()
