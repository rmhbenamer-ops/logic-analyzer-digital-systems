Input = [ (0,0), (0,1), (1,0), (1,1)]

Gates = {
    "AND":[0,0,0,1],
    "OR": [0,1,1,1],
    "NAND": [1,1,1,0],
    "NOR":[1,0,0,0],
    "XOR":[0,1,1,0],
    "XNOR":[1,0,0,1],
    "NOT A": [1, 1, 0, 0],
    "NOT B": [1, 0, 1, 0],
    "BUFFER A": [0, 0, 1, 1],
    "BUFFER B": [0, 1, 0, 1]
}

def identify_gate(outputs):
    for key, value in Gates.items():
        if (value == outputs):
            return key
    return "UNKNOWN"

def unknown_gate(a, b):
    return a & b

def generate_truth_table(gate):
    outputs = []
    for v1, v2 in Input:
        outputs.append(gate(v1,v2))
    return outputs

#Specific identification
def identify_single_input(outputs):
    if outputs == [1, 0]:
        return "NOT"
    elif outputs == [0, 1]:
        return "BUFFER"
    else:
        return "UNKNOWN"

if __name__ == "__main__":
    outputs = generate_truth_table(unknown_gate)
    print(outputs)
    print(identify_gate(outputs))