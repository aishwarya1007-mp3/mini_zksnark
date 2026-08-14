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

    r1cs.add_constraint(A, B, C)
