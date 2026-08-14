def add_circuit(r1cs, x, y, z):
   
    A={ 
        x: 1,
        y: 1
    }
    
    B={
        0: 1 
    }
    
    C= {
        z: 1
    }

    r1cs.add_constraint(A, B, C)
