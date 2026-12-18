#!/usr/bin/env python3
"""Sunset Polyglot — Python edition: a tiny zero-dependency CLI."""

from __future__ import annotations

import sys
from typing import List

VERSION = "1.0.0"
NAME = "lang-python"


def fib(n: int) -> List[int]:
    count = max(0, min(n, 50))
    out: List[int] = []
    a, b = 0, 1
    for _ in range(count):
        out.append(a)
        a, b = b, a + b
    return out


def primes(raw_limit: int) -> List[int]:
    limit = max(2, min(raw_limit, 200))
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    p = 2
    while p * p <= limit:
        if sieve[p]:
            start = p * p
            sieve[start : limit + 1 : p] = b"\x00" * (((limit - start) // p) + 1)
        p += 1
    return [i for i, ok in enumerate(sieve) if ok]


def parse_int(value: str, fallback: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return fallback


def usage() -> str:
    return "\n".join([
        f"Sunset Polyglot - Python CLI v{VERSION}",
        "Usage: python main.py <command> [arg]",
        "Commands:",
        "  hello [name]    Greet someone",
        "  fib [n]         First n Fibonacci numbers (default 10)",
        "  primes [limit]  Primes up to limit (default 30)",
        "  version         Show CLI version",
    ])


def main(argv: List[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "help"
    arg = argv[2] if len(argv) > 2 else ""

    if cmd == "hello":
        print(f"Hello, {arg or 'world'}! Welcome to Python x Sunset Polyglot.")
    elif cmd == "fib":
        print(" ".join(str(x) for x in fib(parse_int(arg, 10))))
    elif cmd == "primes":
        print(" ".join(str(x) for x in primes(parse_int(arg, 30))))
    elif cmd == "version":
        print(f"{NAME} v{VERSION} - sunsetcomp")
    else:
        print(usage())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
