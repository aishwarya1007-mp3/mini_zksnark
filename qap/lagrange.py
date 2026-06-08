from .polynomial import Polynomial
from ..field.finitefield import FieldElement

def lagrange_basis(i, n):
    num = Polynomial ([FieldElement(1)])
    den = FieldElement (1)

    for j in range (1, n+1):
        if j==1:
            continue
        num=num*Polynomial ([FieldElement (j), FieldElement(1)])
        den*=FieldElement(i-j)

        inv=FieldElement(1)/den
        return Polynomial ([c*inv for c in num.coeffs])
    
