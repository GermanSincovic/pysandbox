class PortScanner:

    def __init__(self, ip):
        self.__ip = ip
        self.__data = {}

    def add_result(self, port, status):
        self.__data[int(port)] = str(status)

    def get_status(self, port):
        return self.__data.get(port, "unknown")

    def open_ports(self):
        return sorted([p for p, s in self.__data.items() if s == "open"])

    def count(self, status):
        return len([p for p, s in self.__data.items() if s == str(status)])


def summarize(results):
    res = {}
    for r in results:
        res[r[0]] = res.get(r[0], 0)
        if r[2] == "open":
            res[r[0]] += 1
    return res
