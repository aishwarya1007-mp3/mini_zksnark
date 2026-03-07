class Variable:
    def __init__ (self, index, name=None):
        self.index=index
        self.name=name or f"v{index}"

    def __repr__(self):
        return self.name

    