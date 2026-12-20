#!/usr/bin/env python3
import subprocess
import sys

TESTS = [
    (
        "kab-shi",
        "apertium-kab-shi.kab-shi.t1x",
        "kab-shi.t1x.bin",
        "^ur<prt><neg>/ur<prt><neg>$ ^ili<vblex><pret_neg><p3><sg><m>/ili<vblex><pret_neg><p3><sg><m>$ ^ara<prt><neg>/ara<prt><neg>$^.<sent>/.<sent>$",
        "^ur<prt><neg>$ ^ili<vblex><pret_neg><p3><sg><m>$^.<sent>$",
    ),
    (
        "shi-kab",
        "apertium-kab-shi.shi-kab.t1x",
        "shi-kab.t1x.bin",
        "^ur<prt><neg>/ur<prt><neg>$ ^ili<vblex><pret_neg><p3><sg><m>/ili<vblex><pret_neg><p3><sg><m>$^.<sent>/.<sent>$",
        "^ur<prt><neg>$ ^ili<vblex><pret_neg><p3><sg><m>$ ^ara<prt><neg>$^.<sent>$",
    ),
]

def main():
    failed = 0
    for name, t1x, t1x_bin, inp, expected in TESTS:
        r = subprocess.run(
            ["apertium-transfer", "-b", t1x, t1x_bin],
            input=inp + "\n",
            text=True,
            capture_output=True,
            check=True,
        )
        got = r.stdout.strip()
        if got != expected:
            print(f"FAIL [{name}]:\n  got: {got}\n  exp: {expected}")
            failed += 1
        else:
            print(f"PASS [{name}]: {got}")
    print(f"tests/test_transfer.py: {len(TESTS) - failed}/{len(TESTS)} passed")
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
