from r1cs.constraint import Constraint
def mul_circuit(r1cs, x, y, z):
    A={
        x:1
    }

    B={
        y:1
    }

    C={
        z:1
    }

    constraint = Constraint (A, B, C)
    r1cs.add_constraint(constraint)