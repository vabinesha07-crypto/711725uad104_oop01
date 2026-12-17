class Member:
    def __init__(self, name, limit=2):
        self.name = name
        self.limit = limit
        self._books = []

    @property
    def books(self):
        return self._books

    def record(self, item):
        self._books.append(item)

    def can_borrow(self):
        return len(self._books) < self.limit