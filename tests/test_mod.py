import unittest
from scripts.mod import migrate_line
class T(unittest.TestCase):
    def test_m(self): self.assertEqual(migrate_line("x.dict()"), "x.model_dump()")
