# Ghidra Automated Script – XOR String Detector

This is a **Ghidra** automated script (written in Python for Ghidra's Jython environment) to identify XOR-encrypted strings in malware samples.

## Features
- Iterates through all instructions in the disassembly.
- Detects and logs any XOR instructions.
- Provides a basis for further analysis to reconstruct XORed strings.

## Requirements
- [Ghidra](https://ghidra-sre.org/)
- Python scripting enabled within Ghidra (Jython)

## Installation
1. Open Ghidra.
2. Go to `Window` → `Script Manager`.
3. Click **New Script Directory** or select an existing one.
4. Place this script (`xor_string_detector.py`) in your script directory.

## Usage Example
1. Load a binary into Ghidra.
2. Open the **Script Manager**.
3. Search for `xor_string_detector.py`.
4. Run the script.

Example output:
```
[+] XOR Instruction: 0x00401020 - XOR EAX, EAX
[+] XOR Instruction: 0x00401025 - XOR ECX, EAX
```

## Notes
- The script only detects XOR instructions; you can expand it to perform string reconstruction or further malware analysis.

## License
MIT License – see [LICENSE](LICENSE) file for details.
