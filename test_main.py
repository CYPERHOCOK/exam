import unittest
from main import sort_groups


class TestMain(unittest.TestCase):

    def test_groups(self):
        chisla = [5, 2, 0, 0, 3, 1]
        sort_groups(chisla)
        self.assertEqual(chisla, [2, 5, 0, 0, 1, 3])

    def test_negative(self):
        chisla = [0, 4, -2, 4, -5, 0]
        sort_groups(chisla)
        self.assertEqual(chisla, [0, -5, -2, 4, 4, 0])


if __name__ == "__main__":
    unittest.main()
