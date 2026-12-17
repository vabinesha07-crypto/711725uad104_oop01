class Item:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def describe(self):
        return f"{self.title} by {self.author}"

    def __eq__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return (
            self.title == other.title
            and self.author == other.author
        )

    def __repr__(self):
        return f"Item({self.title!r}, {self.author!r})"