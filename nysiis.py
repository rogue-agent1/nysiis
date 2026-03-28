#!/usr/bin/env python3
"""nysiis - New York State Identification and Intelligence System phonetic encoding."""
import argparse, re

def nysiis(name: str) -> str:
    name = re.sub(r"[^A-Za-z]", "", name.upper()).strip()
    if not name: return ""
    # Translate first chars
    for old, new in [("MAC", "MCC"), ("KN", "NN"), ("K", "C"), ("PH", "FF"), ("PF", "FF"), ("SCH", "SSS")]:
        if name.startswith(old): name = new + name[len(old):]
    # Translate last chars
    for old, new in [("EE", "Y"), ("IE", "Y"), ("DT", "D"), ("RT", "D"), ("RD", "D"), ("NT", "D"), ("ND", "D")]:
        if name.endswith(old): name = name[:-len(old)] + new
    key = [name[0]]
    i = 1
    while i < len(name):
        c = name[i:]
        if c[:2] == "EV": key.append("AF"); i += 2
        elif c[0] in "AEIOU": key.append("A"); i += 1
        elif c[0] == "Q": key.append("G"); i += 1
        elif c[0] == "Z": key.append("S"); i += 1
        elif c[0] == "M": key.append("N"); i += 1
        elif c[:2] == "KN": key.append("N"); i += 2
        elif c[0] == "K": key.append("C"); i += 1
        elif c[:3] == "SCH": key.append("SSS"); i += 3
        elif c[:2] == "PH": key.append("FF"); i += 2
        elif c[0] == "H":
            prev = name[i-1] if i > 0 else ""
            nxt = name[i+1] if i+1 < len(name) else ""
            if prev not in "AEIOU" or nxt not in "AEIOU":
                key.append(prev if prev in "AEIOU" else key[-1] if key else "")
            i += 1
        elif c[0] == "W":
            prev = name[i-1] if i > 0 else ""
            if prev in "AEIOU": key.append(prev)
            i += 1
        else:
            key.append(c[0]); i += 1
    # Remove consecutive dupes
    result = [key[0]]
    for k in key[1:]:
        if k != result[-1]: result.append(k)
    code = "".join(result)
    if code.endswith("S") and len(code) > 1: code = code[:-1]
    if code.endswith("AY"): code = code[:-2] + "Y"
    if code.endswith("A") and len(code) > 1: code = code[:-1]
    return code[:6]

def main():
    p = argparse.ArgumentParser(description="NYSIIS encoding")
    p.add_argument("names", nargs="+")
    p.add_argument("-c", "--compare", action="store_true")
    args = p.parse_args()
    if args.compare and len(args.names) >= 2:
        n1, n2 = nysiis(args.names[0]), nysiis(args.names[1])
        print(f"{args.names[0]} -> {n1}")
        print(f"{args.names[1]} -> {n2}")
        print(f"Match: {n1 == n2}")
    else:
        for n in args.names:
            print(f"{n} -> {nysiis(n)}")

if __name__ == "__main__":
    main()
