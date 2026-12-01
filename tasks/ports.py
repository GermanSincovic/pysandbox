def validate_port(value):
    if type(value) is str:
        value = int(value.strip())
    if value in range(1, 65536):
        return value
    else:
        raise ValueError


def parse_ports(text):
    return sorted(list(set(int(port) for port in text.split(",") if port.strip().isdigit())))
