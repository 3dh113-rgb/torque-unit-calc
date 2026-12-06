#!/usr/bin/env python3
"""Convert torque units with conventional factors (not a fastener guide)."""

from __future__ import annotations

import argparse
import sys
from typing import Dict

# Convert each unit TO N·m (newton-metre), then to target.
# Factors are exact or conventional definitions commonly used in engineering tables.
TO_NM: Dict[str, float] = {
    "nm": 1.0,           # N·m
    "n.m": 1.0,
    "n·m": 1.0,
    "lbfft": 1.3558179483314004,  # international foot-pound (exact: 1.3558179483314004)
    "lbf.ft": 1.3558179483314004,
    "lbf·ft": 1.3558179483314004,
    "ft.lbf": 1.3558179483314004,
    "lbfin": 0.1129848290276167,  # 1/12 of lbf·ft
    "lbf.in": 0.1129848290276167,
    "lbf·in": 0.1129848290276167,
    "in.lbf": 0.1129848290276167,
    "kgfm": 9.80665,     # kgf·m using standard gravity 9.80665 m/s²
    "kgf.m": 9.80665,
    "kgf·m": 9.80665,
    "kgfcm": 0.0980665,  # kgf·cm
    "kgf.cm": 0.0980665,
    "kgf·cm": 0.0980665,
}

CANONICAL = {
    "nm": "N·m",
    "n.m": "N·m",
    "n·m": "N·m",
    "lbfft": "lbf·ft",
    "lbf.ft": "lbf·ft",
    "lbf·ft": "lbf·ft",
    "ft.lbf": "lbf·ft",
    "lbfin": "lbf·in",
    "lbf.in": "lbf·in",
    "lbf·in": "lbf·in",
    "in.lbf": "lbf·in",
    "kgfm": "kgf·m",
    "kgf.m": "kgf·m",
    "kgf·m": "kgf·m",
    "kgfcm": "kgf·cm",
    "kgf.cm": "kgf·cm",
    "kgf·cm": "kgf·cm",
}


def normalize_unit(u: str) -> str:
    s = u.strip().lower().replace(" ", "")
    s = s.replace("·", "").replace(".", "").replace("-", "")
    # map cleaned forms
    aliases = {
        "nm": "nm",
        "newtonmetre": "nm",
        "newtonmeter": "nm",
        "lbfft": "lbfft",
        "ftlbf": "lbfft",
        "ftlb": "lbfft",
        "lbfin": "lbfin",
        "inlbf": "lbfin",
        "inlb": "lbfin",
        "kgfm": "kgfm",
        "kgfcm": "kgfcm",
    }
    # also accept with middot already stripped from TO_NM keys style
    if s in aliases:
        return aliases[s]
    # try direct TO_NM keys with dots/middots removed matching
    for key in ("nm", "lbfft", "lbfin", "kgfm", "kgfcm"):
        if s == key:
            return key
    raise ValueError(
        f"unknown unit {u!r}; use N·m, lbf·ft, lbf·in, kgf·m, kgf·cm "
        f"(aliases: nm, lbfft, lbfin, kgfm, kgfcm)"
    )


def convert(value: float, from_unit: str, to_unit: str) -> float:
    src = normalize_unit(from_unit)
    dst = normalize_unit(to_unit)
    nm = value * TO_NM[src]
    return nm / TO_NM[dst]


def display_name(u: str) -> str:
    key = normalize_unit(u)
    return {
        "nm": "N·m",
        "lbfft": "lbf·ft",
        "lbfin": "lbf·in",
        "kgfm": "kgf·m",
        "kgfcm": "kgf·cm",
    }[key]


def _fmt(x: float) -> str:
    return f"{x:.8g}"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="torque-unit-calc",
        description=(
            "Convert torque units (N·m, lbf·ft, lbf·in, kgf·m, kgf·cm). "
            "Not a fastener tightening guide."
        ),
    )
    p.add_argument("--value", type=float, required=True, help="Numeric value")
    p.add_argument("--from", dest="from_unit", required=True, help="Source unit")
    p.add_argument("--to", dest="to_unit", required=True, help="Target unit")
    p.add_argument(
        "--show-factors",
        action="store_true",
        help="Also print conversion factors to N·m",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        out = convert(args.value, args.from_unit, args.to_unit)
        src_n = display_name(args.from_unit)
        dst_n = display_name(args.to_unit)
        print(f"{_fmt(args.value)} {src_n} = {_fmt(out)} {dst_n}")
        if args.show_factors:
            print("factors to N·m:")
            print("  1 N·m     = 1 N·m")
            print("  1 lbf·ft  = 1.3558179483314004 N·m")
            print("  1 lbf·in  = 0.1129848290276167 N·m")
            print("  1 kgf·m   = 9.80665 N·m  (g0 = 9.80665 m/s²)")
            print("  1 kgf·cm  = 0.0980665 N·m")
        print("note: unit conversion only — not a fastener tightening guide")
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
