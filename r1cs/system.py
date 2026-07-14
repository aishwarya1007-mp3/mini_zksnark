from .variable import Variable
from field.finitefield import FieldElement
from r1cs.constraint import Constraint


class R1CSSystem:

    def __init__(self, field_prime):
        self.p = field_prime
        self.variables = [Variable(0, "1")]  # Constant one variable
        self.constraints = []
        self.witness = [FieldElement(1, self.p)]

    def new_variable(self, value=None, name=None):
        idx = len(self.variables)
        var = Variable(idx, name)
        self.variables.append(var)

        if isinstance(value, FieldElement):
            self.witness.append(value)
        elif value is not None:
            self.witness.append(FieldElement(value, self.p))
        else:
            self.witness.append(FieldElement(0, self.p))

        return var

    def add_constraint(self, A, B, C):
        self.constraints.append(
            Constraint(A, B, C)
        )

    def is_satisfied(self):
        return all(
            constraint.is_satisfied(self.witness)
            for constraint in self.constraints
        )