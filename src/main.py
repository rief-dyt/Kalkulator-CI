"""CLI: python -m src.main 192.168.1.10/24"""
import sys

from src.subnet_calc import calculate_subnet


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("Penggunaan: python -m src.main <ip>/<prefix>")
        return 1
    status = 0
    for cidr in args:
        try:
            r = calculate_subnet(cidr)
        except ValueError as exc:
            print(f"{cidr}: ERROR - {exc}")
            status = 2
            continue
        print(f"Input        : {cidr}")
        print(f"Netmask      : {r['netmask']}")
        print(f"Wildcard     : {r['wildcard']}")
        print(f"Network      : {r['network']}")
        print(f"Broadcast    : {r['broadcast']}")
        print(f"Rentang host : {r['first_host']} - {r['last_host']}")
        print(f"Jumlah host  : {r['usable_hosts']}")
    return status


if __name__ == "__main__":
    sys.exit(main())
