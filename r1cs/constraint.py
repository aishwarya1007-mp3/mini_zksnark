from field.finitefield import FieldElement

class Constraint:

    def __init__(self, A, B, C):
        self.A = A
        self.B = B
        self.C = C

    def is_satisfied(self, witness):

        def get_value(var):
            if isinstance(var, int):
                return witness[var]
            return witness[var.index]

        a_val = FieldElement(0)
        b_val = FieldElement(0)
        c_val = FieldElement(0)

        for var, coeff in self.A.items():
            a_val += FieldElement(coeff) * get_value(var)

        for var, coeff in self.B.items():
            b_val += FieldElement(coeff) * get_value(var)

        for var, coeff in self.C.items():
            c_val += FieldElement(coeff) * get_value(var)

        return (a_val * b_val) == c_val

    def __repr__(self):
        return (
            f"Constraint("
            f"A={self.A}, "
            f"B={self.B}, "
            f"C={self.C})"
        )