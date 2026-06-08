import random
import secrets

from py_ecc.bls12_381 import G1, G2, add, multiply, curve_order
from ..field.finitefield import FieldElement 

class KZGSetup:
    def __init__ (self, maxdegree):
        self.maxdegree=maxdegree
        self.s=self._generate_secret()
        self.srs=self._generate_srs()

    def _generate_secret(self):
        return secrets.randbelow(curve_order - 1) + 1
    
    def _generate_srs(self):
        g1_powers=[]
        current_power=1

        for _ in range (self.maxdegree + 1):
            point= multiply (G1, current_power)
            g1_powers.append(point)
            current_power=(current_power * self.s)%curve_order

        g2_s=multiply(G2, self.s)

        return {
            "g1_powers": g1_powers,
            "g2": G2,
            "g2_s": g2_s
        }

    def generate_srs(self, maxdegree):
        setup=KZGSetup(maxdegree)
        return setup.srs



    
    
        


        
        

 

            
