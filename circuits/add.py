from r1cs.constraint import Constraint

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

    constraint = Constraint (A, B, C)
    r1cs.add_constraint(constraint)