from ..field.finitefield import FieldElement

class Polynomial:
    def __init__(self, coeffs):
        self.coeffs=coeffs

    def eval(self, x):
        result = FieldElement(0) #sets result to 0
        power = FieldElement(1) #sets powet to 1

        for c in self.coeffs:
            result += c* power
            power *= x
        return result
    
    def __add__(self, other):
        n = max (len (self.coeffs), len (other.coeffs)) 
        new=[]
        for i in range (n):
            a = self.coeffs[i] if i < len (self.coeffs) else FieldElement(0)
            b = other.coeffs[i] if i< len(self.coeffs) else FieldElement(0)
            new.append(a+b)
        return Polynomial(new)
    
    def __mul__(self, other):
        res = [FieldElement(0)]*(len(self.coeffs) + len(other.coeffs)-1 )
        for i, a in enumerate (self.coeffs):
            for j, b in enumerate (other.coeffs):
                res[i+j]+=a*b
        return Polynomial (res)
    
    def __sub__(self, other):
        n = max(len(self.coeffs), len(other.coeffs))
        new = []

        for i in range(n):
            a = self.coeffs[i] if i < len(self.coeffs) else FieldElement(0)
            b = other.coeffs[i] if i < len(other.coeffs) else FieldElement(0)
            new.append(a - b)

        return Polynomial(new)


    def divide_by_linear(self, z):
        n = len(self.coeffs) - 1

        if n <= 0:
            return Polynomial([FieldElement(0)])

        quotient = [FieldElement(0)] * n

        quotient[n - 1] = self.coeffs[n]

        for i in range(n - 2, -1, -1):
            quotient[i] = self.coeffs[i + 1] + quotient[i + 1] * z

        return Polynomial(quotient)