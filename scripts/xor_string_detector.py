# Ghidra Python script to detect XOR strings
from ghidra.program.model.listing import CodeUnit

def find_xor_strings():
    listing = currentProgram.getListing()
    instructions = listing.getInstructions(True)
    
    for instr in instructions:
        if "xor" in instr.toString().lower():
            print(f"[+] XOR Instruction: {instr.getAddress()} - {instr}")
            # Perform further analysis to reconstruct XORed strings here

find_xor_strings()
