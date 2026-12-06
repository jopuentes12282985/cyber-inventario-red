"""Detect duplicate IPs and missing owners in supplied asset inventory."""

import ipaddress
from collections import Counter
def analyze(data):
    assets=data["assets"]
    addresses=[str(ipaddress.ip_address(a["ip"])) for a in assets]
    return {"duplicates":sorted(k for k,v in Counter(addresses).items() if v>1),"unowned":sorted(a["id"] for a in assets if not a.get("owner","").strip())}

def main():
    import argparse
    import json
    import sys
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON input file; omit to read stdin")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8")) if args.input else json.load(sys.stdin)
        print(json.dumps(analyze(data), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError, OverflowError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")

if __name__ == "__main__":
    main()

