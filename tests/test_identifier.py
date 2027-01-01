from src.identifier import generate_truth_table, identify_gate


#Previous simple tests
"""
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
"""

import unittest

from src.identifier import (
    identify_gate,
    identify_single_input,
    generate_truth_table
)


class TestIdentifier(unittest.TestCase):

    def test_and(self):
        self.assertEqual(identify_gate([0, 0, 0, 1]), "AND")

    def test_or(self):
        self.assertEqual(identify_gate([0, 1, 1, 1]), "OR")

    def test_nand(self):
        self.assertEqual(identify_gate([1, 1, 1, 0]), "NAND")

    def test_nor(self):
        self.assertEqual(identify_gate([1, 0, 0, 0]), "NOR")

    def test_xor(self):
        self.assertEqual(identify_gate([0, 1, 1, 0]), "XOR")

    def test_xnor(self):
        self.assertEqual(identify_gate([1, 0, 0, 1]), "XNOR")

    def test_not_a(self):
        self.assertEqual(identify_gate([1, 1, 0, 0]), "NOT A")

    def test_not_b(self):
        self.assertEqual(identify_gate([1, 0, 1, 0]), "NOT B")

    def test_buffer_a(self):
        self.assertEqual(identify_gate([0, 0, 1, 1]), "BUFFER A")

    def test_buffer_b(self):
        self.assertEqual(identify_gate([0, 1, 0, 1]), "BUFFER B")

    def test_single_not(self):
        self.assertEqual(identify_single_input([1, 0]), "NOT")

    def test_single_buffer(self):
        self.assertEqual(identify_single_input([0, 1]), "BUFFER")

    def test_single_unknown(self):
        self.assertEqual(identify_single_input([0, 0]), "UNKNOWN")

    def test_unknown(self):
        self.assertEqual(identify_gate([0, 0, 0, 0]), "UNKNOWN")

    def test_inconclusive(self):
        self.assertEqual(identify_gate([1, None, 1, 0]), "UNKNOWN")

    def test_generate_truth_table(self):
        def and_gate(a, b):
            return a & b

        self.assertEqual(
            generate_truth_table(and_gate),
            [0, 0, 0, 1]
        )


if __name__ == "__main__":
    unittest.main()