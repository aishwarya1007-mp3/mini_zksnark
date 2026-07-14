def mimc_circuit(r1cs, x, k, c):

    const = r1cs.new_variable(c, "c")

    # -----------------------------
    # t = x + k
    # -----------------------------

    t = r1cs.new_variable(
        r1cs.witness[x.index].value +
        r1cs.witness[k.index].value,
        "t"
    )

    A = {
        x: 1,
        k: 1
    }

    B = {
        0: 1
    }

    C = {
        t: 1
    }

    r1cs.add_constraint(A, B, C)

    # -----------------------------
    # t2 = t + c
    # -----------------------------

    t2 = r1cs.new_variable(
        r1cs.witness[t.index].value + c,
        "t2"
    )

    A = {
        t: 1,
        const: 1
    }

    B = {
        0: 1
    }

    C = {
        t2: 1
    }

    r1cs.add_constraint(A, B, C)

    # -----------------------------
    # t3 = t2²
    # -----------------------------

    t3 = r1cs.new_variable(
        r1cs.witness[t2.index] *
        r1cs.witness[t2.index],
        "t3"
    )

    A = {
        t2: 1
    }

    B = {
        t2: 1
    }

    C = {
        t3: 1
    }

    r1cs.add_constraint(A, B, C)

    # -----------------------------
    # out = t3 × t2
    # -----------------------------

    out = r1cs.new_variable(
        r1cs.witness[t3.index] *
        r1cs.witness[t2.index],
        "out"
    )

    A = {
        t3: 1
    }

    B = {
        t2: 1
    }

    C = {
        out: 1
    }

    r1cs.add_constraint(A, B, C)

    return out