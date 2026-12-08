#!/usr/bin/env python3
"""Gate tests for main.validate_entry. Run: python3 test_gate.py"""

import unittest

import main


class GateTests(unittest.TestCase):
    def test_entry_is_valid(self):
        self.assertEqual(main.validate_entry(main.ENTRY), main.ENTRY)

    def test_empty_raises(self):
        with self.assertRaises(AssertionError):
            main.validate_entry("")

    def test_whitespace_only_raises(self):
        with self.assertRaises(AssertionError):
            main.validate_entry(" \t  ")

    def test_overlong_raises(self):
        with self.assertRaises(AssertionError):
            main.validate_entry("x" * (main.MAX_LINE_CHARS + 1))

    def test_newline_raises(self):
        with self.assertRaises(AssertionError):
            main.validate_entry("one line\ntwo lines")

    def test_carriage_return_raises(self):
        with self.assertRaises(AssertionError):
            main.validate_entry("one line\rtwo lines")


if __name__ == "__main__":
    unittest.main()
