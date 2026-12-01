import ipaddress


def is_valid_ipv4(ip):
    ip_chunks = ip.strip().split(".")
    if len(ip_chunks) != 4:
        return False
    for c in ip_chunks:
        if len(c) > 1 and c[0] == "0":
            return False
        if not c.isdigit():
            return False
        if int(c) not in range(256):
            return False

    return True


def network_info(cidr):
    res = ipaddress.IPv4Network(cidr, strict=False)
    return {
        "network": res.network_address.compressed,
        "broadcast": res.broadcast_address.compressed,
        "hosts": res.num_addresses - 2
    }


def same_subnet(ip1, ip2, prefix):
    return ipaddress.IPv4Network.compare_networks(
        ipaddress.IPv4Network(f"{ip1}/{prefix}", strict=False),
        ipaddress.IPv4Network(f"{ip2}/{prefix}", strict=False)
    ) == 0
