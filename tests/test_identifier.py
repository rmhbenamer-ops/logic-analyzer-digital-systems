from src.identifier import generate_truth_table, identify_gate

def and_gate(a, b):
    return a & b

def or_gate(a, b):
    return a | b

def nand_gate(a, b):
    return 1 - (a & b)

def nor_gate(a, b):
    return 1 - (a | b)

def xor_gate(a, b):
    return a ^ b

def xnor_gate(a, b):
    return 1 - (a ^ b)

#identifies gate after creating a truth table list for it
#checks against the expected gate
assert identify_gate(generate_truth_table(and_gate)) == "AND"
assert identify_gate(generate_truth_table(or_gate)) == "OR"
assert identify_gate(generate_truth_table(nand_gate)) == "NAND"
assert identify_gate(generate_truth_table(nor_gate)) == "NOR"
assert identify_gate(generate_truth_table(xor_gate)) == "XOR"
assert identify_gate(generate_truth_table(xnor_gate)) == "XNOR"

print("All tests passed!")