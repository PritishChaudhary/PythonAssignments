class InMemoryRepo:
    def __init__(self):
        self._items = {}

    def add(self, key, value):
        if key in self._items:
            raise KeyError("duplicate")
        self._items[key] = value

    def get(self, key):
        return self._items[key]

    def clear(self):
        self._items.clear()