#!/usr/bin/env python3
"""Tests for torque_unit_calc."""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from torque_unit_calc import convert, main, normalize_unit


class TestConvert(unittest.TestCase):
    def test_identity(self):
        self.assertAlmostEqual(convert(10.0, "N·m", "nm"), 10.0)

    def test_lbfft_to_nm(self):
        self.assertAlmostEqual(convert(1.0, "lbf·ft", "N·m"), 1.3558179483314004)

    def test_lbfin_is_twelfth(self):
        ft = convert(12.0, "lbf·in", "lbf·ft")
        self.assertAlmostEqual(ft, 1.0, places=10)

    def test_kgfm(self):
        self.assertAlmostEqual(convert(1.0, "kgf·m", "N·m"), 9.80665)

    def test_roundtrip(self):
        v = convert(25.0, "N·m", "lbf·ft")
        back = convert(v, "lbf·ft", "N·m")
        self.assertAlmostEqual(back, 25.0, places=10)

    def test_bad_unit(self):
        with self.assertRaises(ValueError):
            normalize_unit("horsepower")


class TestCLI(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(
            main(["--value", "10", "--from", "N·m", "--to", "lbf·ft"]), 0
        )

    def test_factors(self):
        self.assertEqual(
            main(
                [
                    "--value",
                    "1",
                    "--from",
                    "kgf·m",
                    "--to",
                    "N·m",
                    "--show-factors",
                ]
            ),
            0,
        )


if __name__ == "__main__":
    unittest.main()
