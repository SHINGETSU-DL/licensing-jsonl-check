import unittest
from tool import solve
CASES = [["", {"valid": 0, "invalid_lines": []}], ["{\"x\":1}\nnope\n\n[1,2]\n", {"valid": 2, "invalid_lines": [2]}], ["null\ntrue\n{\n42", {"valid": 3, "invalid_lines": [3]}], ["\n{\"bad\": }\n\"id\"", {"valid": 1, "invalid_lines": [2]}]]
class ContractTests(unittest.TestCase):
    def test_contract(self):
        for inp, expected in CASES:
            with self.subTest(inp=inp):
                self.assertEqual(solve(inp), expected)
