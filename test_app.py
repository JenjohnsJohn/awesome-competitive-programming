import unittest
import app

class Tests(unittest.TestCase):
    def test_ranges(self):
        self.assertEqual(app.answer([3,-1,4,2],[(0,2),(1,4),(2,2)]),[2,5,0])
        with self.assertRaises(ValueError):
            app.answer([1],[(0,2)])

if __name__ == "__main__":
    unittest.main()
