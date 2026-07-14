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
            raise TypeError ("Operation requires another FieldElement ")
         if self.p!=other.p:
            raise ValueError (" Cannot Operate on elements from different field! ")
       
        
    @staticmethod
    def random_element():
        return FieldElement(
            random.randint(
                0,
                default_prime - 1
        )
    )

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
        return FieldElement(
            -self.value,
            self.p
    )
    
    def __pow__(self, exponent):
        return FieldElement(
            pow(self.value, exponent, self.p),
            self.p
    )        

    def inverse(self):
        if self.value == 0:
            raise ZeroDivisionError(
                "Zero has no multiplicative inverse"
        )

        return FieldElement(
            pow(self.value, -1, self.p),
            self.p
    )
    
    def __rmul__(self, other):
        if isinstance(other, int):
            return FieldElement(
                other * self.value,
                self.p
            )
        return NotImplemented     
            
    def __radd__(self, other):
        if isinstance(other, int):
            return FieldElement(
                other + self.value,
                self.p
            )

        return NotImplemented
        
           
    #----comparisons-----

    def __eq__ (self, other):
        return (
            isinstance(other, FieldElement)
            and self.value==other.value
            and self.p==other.p
        )

    def __repr__ (self):
        return f"FieldElement({self.value})"
