import random

default_prime= 2**61-1

class FieldElement:

    def __init__(self, value: int, prime: int= default_prime):
        if prime<=2:
            raise ValueError("Prime must be greater than 2")
        self.p= prime
        self.value= value % prime

    # ----Helpers----

    def check_same_field(self, other):
        if not isinstance (other, FieldElement):
            raise ValueError ("Operation requires another FieldElement ")
        if self.p!=other.p:
            raise ValueError (" Cannot Operate on elements from different field! ")
        
    def __repr__(self):
        return f"FieldElement({self.value}, p={self.p})"
    

        
    # ----Arithmetic operations-----

    def __add__(self, other):
        self.check_same_field(other)
        return FieldElement (self.value + other.value, self.p)
    
    def __sub__(self, other):
        self.check_same_field(other)
        return FieldElement (self.value - other.value, self.p)
    
    def __mul__(self, other):
        self.check_same_field(other)
        return FieldElement (self.value * other.value, self.p)
    
    def __truediv__(self, other):
        self.check_same_field(other)
        if other.value==0:
            raise ValueError ("Division by zero in finite field")
        inv= pow(other.value, -1, self.p)
        return FieldElement (self.value * inv, self.p)
    
    def __neg__(self):
        return FieldElement (-self.value, self.p)
    
    def __pow__(self, n):
        if not isinstance (n, int) and n<0:
            raise ValueError ("Exponent must be non-negative integer") #not using assert for python -0
        return FieldElement(pow(self.value, n, self.p), self.p)

    def inverse(self):
        if self.value==0:
            raise ValueError ("Zero has no inverse in a field")
        return FieldElement(pow(self.value, -1, self.p), self.p)
        
    #----comparisons-----

    def __eq__ (self, other):
        return (
            isinstance(other, FieldElement)
            and self.value==other.value
            and self.p==other.p
        )


