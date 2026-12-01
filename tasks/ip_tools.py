import ipaddress


def is_valid_ipv4(ip):
    ip_chunks = ip.split(".")
    if ip != ip.strip():
        return False
    if len(ip_chunks) != 4:
        return False
    for c in ip_chunks:
        if len(c) > 1 and c[0] == "0":
            return False
        if not c.isdigit() or not c.isascii():
            return False
        if int(c) not in range(256):
            return False

    return True


def network_info(cidr):
    res = ipaddress.IPv4Network(cidr, strict=False)
    if res.prefixlen == 31:
        hosts = 2
    elif res.prefixlen == 32:
        hosts = 1
    else:
        hosts = res.num_addresses - 2
    return {
        "network": res.network_address.compressed,
        "broadcast": res.broadcast_address.compressed,
        "hosts": hosts
    }


def same_subnet(ip1, ip2, prefix):
    this = ipaddress.IPv4Network(f"{ip1}/{prefix}", strict=False)
    that = ipaddress.IPv4Network(f"{ip2}/{prefix}", strict=False)
    return this == that
