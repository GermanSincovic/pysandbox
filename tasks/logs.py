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
    """Generator: yield the list in parts of `size` elements. Use yield.

    list(chunks([1, 2, 3, 4, 5], 2)) -> [[1, 2], [3, 4], [5]]
    list(chunks([1, 2, 3, 4], 2))    -> [[1, 2], [3, 4]]   (no empty tail!)
    list(chunks([], 3))              -> []
    """
    while items:
        yield [items.pop(0) for _ in range(size) if items]
