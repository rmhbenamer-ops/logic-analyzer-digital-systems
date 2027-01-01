from src.identifier import generate_truth_table, identify_gate
from src.gpio_interface import read_gate_multiple
def main():

    outputs = generate_truth_table(read_gate_multiple)
    gate_name = identify_gate(outputs)

    print("Truth table:", outputs)
    print("Identified gate:", gate_name)


if __name__ == "__main__":
    main()
