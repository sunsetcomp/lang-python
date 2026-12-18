import unittest

import main


class SunsetCliTests(unittest.TestCase):
    def test_fib(self):
        self.assertEqual(main.fib(10), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])

    def test_primes(self):
        self.assertEqual(main.primes(30), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_limits(self):
        self.assertEqual(len(main.fib(100)), 50)
        self.assertEqual(main.primes(1), [2])


if __name__ == "__main__":
    unittest.main()