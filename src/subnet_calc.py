"""Kalkulator subnet IPv4."""
import ipaddress


def parse_cidr(cidr: str) -> ipaddress.IPv4Interface:
    """Parse '192.168.1.10/24' (atau '192.168.1.10/255.255.255.0').

    Melempar ValueError jika format salah, prefix tidak ada, atau bukan IPv4.
    """
    if not isinstance(cidr, str) or "/" not in cidr:
        raise ValueError("Format harus IP/prefix, contoh 192.168.1.10/24")
    try:
        iface = ipaddress.ip_interface(cidr.strip())
    except ValueError as exc:
        raise ValueError(f"Alamat tidak valid: {cidr}") from exc
    if iface.version != 4:
        raise ValueError("Hanya IPv4 yang didukung")
    return iface


def prefix_to_netmask(prefix: int) -> str:
    """Mengubah prefix (0-32) menjadi netmask, contoh 24 -> 255.255.255.0."""
    if not isinstance(prefix, int) or isinstance(prefix, bool) or not 0 <= prefix <= 32:
        raise ValueError("Prefix harus bilangan bulat 0-32")
    return str(ipaddress.IPv4Network(f"0.0.0.0/{prefix}").netmask)


def netmask_to_prefix(netmask: str) -> int:
    """Mengubah netmask menjadi prefix, contoh 255.255.255.0 -> 24."""
    try:
        return ipaddress.IPv4Network(f"0.0.0.0/{netmask}").prefixlen
    except ValueError as exc:
        raise ValueError(f"Netmask tidak valid: {netmask}") from exc


def calculate_subnet(cidr: str) -> dict:
    """Menghitung informasi lengkap sebuah subnet."""
    iface = parse_cidr(cidr)
    net = iface.network
    prefix = net.prefixlen
    total = net.num_addresses

    if prefix == 32:
        usable = 1
        first = last = net.network_address
    elif prefix == 31:
        usable = 2
        first = net.network_address
        last = net.broadcast_address
    else:
        usable = total - 1
        first = net.network_address + 1
        last = net.broadcast_address - 1

    return {
        "ip": str(iface.ip),
        "prefix": prefix,
        "netmask": str(net.netmask),
        "wildcard": str(net.hostmask),
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "first_host": str(first),
        "last_host": str(last),
        "total_addresses": total,
        "usable_hosts": usable,
    }


def is_ip_in_network(ip: str, cidr: str) -> bool:
    """True jika `ip` berada di dalam jaringan `cidr`."""
    try:
        address = ipaddress.IPv4Address(ip.strip())
    except (ValueError, AttributeError) as exc:
        raise ValueError(f"IP tidak valid: {ip}") from exc
    return address in parse_cidr(cidr).network


def split_network(cidr: str, new_prefix: int) -> list:
    """Membagi jaringan menjadi subnet-subnet dengan prefix baru."""
    net = parse_cidr(cidr).network
    if not isinstance(new_prefix, int) or not net.prefixlen < new_prefix <= 32:
        raise ValueError("Prefix baru harus lebih besar dari prefix awal dan maksimal 32")
    return [str(s) for s in net.subnets(new_prefix=new_prefix)]
