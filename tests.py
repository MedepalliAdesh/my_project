# tests.py

import unittest
from main import to_upper

class MyTestCase(unittest.TestCase):
    def test_to_upper(self):
        """Tests if the to_upper function correctly capitalizes a string."""
        name = "Adesh"
        upper_name = to_upper(name)
        self.assertEqual(upper_name, "SHARAN")

if __name__ == '__main__':
    unittest.main()