import unittest
from core import scan_python_source

class TestAstScanner(unittest.TestCase):
    def test_unused_and_unreachable(self):
        code = "import os\nimport json\ndef _helper():\n    return 1\n    y = 2\nprint(json.dumps({}))"
        res = scan_python_source(code)
        self.assertEqual([x["name"] for x in res["unused_imports"]], ["os"])
        self.assertEqual([x["name"] for x in res["unused_private_functions"]], ["_helper"])
        self.assertEqual(len(res["unreachable_code"]), 1)

if __name__ == "__main__":
    unittest.main()
