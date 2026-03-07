def mimc_circuit(r1cs, x, k, c, out):

    #round one
    # t=t+k
    t=r1cs.new_variable("t", r1cs.witness[x].value + r1cs.witness[k].value)

    A={
        x:1, k:1
    }
    B={
        0:1
    }
    C={
        t:1
    }
    r1cs.add_constraint(A, B, C)

    
    #t2=t+c
    t2=r1cs.new_variable("t2", r1cs.witness[t].value + c)
    A={
        t:1,
        c:1
    }

    B={
        0:1
    }

    C={
        t2:1
    }
    r1cs.add_constraint(A, B, C)


    #t3=t2*t2
    t3=r1cs.new_variable("t3", r1cs.variable[t2]*r1cs.variable[t2])
    A={
        t2:1
    }
    B={
        t2:1
    }
    C={
        t3:1
    }
    r1cs.add_constraint(A, B, C)


    #out=t3*t2
    out=r1cs.new_variable("out", r1cs.variable[t3]* r1cs.variablr[t2])
    A={
        t3:1
    }
    B={
        t2:1
    }
    C={
        out:1
    }
    r1cs.add_constraint(A, B, C)

