class WordCounter:
    def __init__(self):
        self.__data = []

    def add_word(self, word):
        self.__data.append(word)

    def get_count(self, word):
        # return len([w for w in self.__data if w == word])
        return self.__data.count(word)


def top_ips(lines, n):
    ips = [line.split(" ")[0].strip() for line in lines if line != ""]
    return [(x, ips.count(x)) for x in ips][:n]


def chunks(items, size):
    while items:
        yield [items.pop(0) for _ in range(size) if items]
