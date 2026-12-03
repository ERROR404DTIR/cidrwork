import unittest
from main import describe, split_network, overlaps
class Tests(unittest.TestCase):
 def test_v4(self):
  d=describe("192.0.2.0/24"); self.assertEqual(d["usable_addresses"],254); self.assertEqual(d["first_usable"],"192.0.2.1")
 def test_v6(self):
  d=describe("2001:db8::/126"); self.assertEqual(d["addresses"],4); self.assertEqual(d["version"],6)
 def test_split(self): self.assertEqual(len(split_network("10.0.0.0/24",26)),4)
 def test_overlap(self):
  self.assertEqual(len(overlaps(["10.0.0.0/24","10.0.0.128/25"])),1)
  self.assertEqual(len(overlaps(["10.0.0.0/24","2001:db8::/32"])),0)
if __name__=="__main__": unittest.main()
