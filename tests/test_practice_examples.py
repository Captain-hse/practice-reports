"""Tests for the examples from practice 3."""

import unittest
from unittest.mock import patch

from practice_report.testing_examples import announce, divide


class PracticeExamplesTests(unittest.TestCase):
    def test_divide_returns_quotient(self) -> None:
        self.assertEqual(divide(10, 2), 5)

    def test_divide_raises_for_zero_denominator(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    @patch("builtins.print")
    def test_announce_uses_print_with_message(self, mocked_print) -> None:
        announce("Hello, tests!")
        mocked_print.assert_called_once_with("Hello, tests!")


if __name__ == "__main__":
    unittest.main()
