#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

The line: "I was late because my front door lock changed its password
overnight and refused to tell me the new one."

Why this line works:
- The excuse turns a dumb piece of hardware into a petty IT
  department. A door lock changing its own password is a security
  upgrade nobody asked for, installed at 3 a.m. by a lock that
  decided its owner's memorised code was a vulnerability. The owner
  is locked out of their own house by their own security.
- "Refused to tell me the new one" is the punchline's engine. The
  lock is not broken, it is uncooperative: it knows the password, it
  just will not share it — like every password-reset email that
  arrives five minutes after you give up and go home. The human is
  not late because of traffic or oversleeping, but because of a
  password reset they were never told about.
- It is relatable in the modern world. Everyone has been locked out
  of an account by a forgotten password or a forced reset; here the
  same misery happens to a physical front door, at 8 a.m., with the
  boss waiting.
- The line is a good excuse because it blames a security policy, and
  nobody argues with a security policy. The lock did its job too
  well, and the employee paid the price for it.
- It also works because the lock is the only suspect: no traffic, no
  alarm clock, no snooze button — just a small metal box that decided
  to enforce a password rotation policy without telling its owner.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# Late because the front door lock changed its password overnight and
# refused to share the new one. Locked out by my own security policy.
LINE = "I was late because my front door lock changed its password overnight and refused to tell me the new one."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
