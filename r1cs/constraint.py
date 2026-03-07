class constraint:
    def __init__(self, A, B, C):
        self.A=A
        self.B=B
        self.C=C

    def is_satisfied(self, witness):
        return self.A.evaluate(witness) * self.B.evaluate(witness)==self.C.evaluate(witness)

    def __repr__(self):
        return f"({self.A})*({self.B})=({self.B})"

    