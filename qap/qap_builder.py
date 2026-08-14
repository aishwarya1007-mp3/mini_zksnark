from qap.lagrange import lagrange_basis
from qap.polynomial import Polynomial
from field.finitefield import FieldElement


def build_qap(r1cs):
    m = len(r1cs.constraints)
    n = len(r1cs.witness)

    A_polys = [Polynomial([FieldElement(0)]) for _ in range(n)]
    B_polys = [Polynomial([FieldElement(0)]) for _ in range(n)]
    C_polys = [Polynomial([FieldElement(0)]) for _ in range(n)]

    for i, cons in enumerate(r1cs.constraints, start=1):
        Li = lagrange_basis(i, m)

        for var, coeff in cons.A.items():
            index = var if isinstance(var, int) else var.index
            A_polys[index] = (
            A_polys[index]
            + Polynomial([FieldElement(coeff)]) * Li
    )

        for var, coeff in cons.B.items():
            index = var if isinstance(var, int) else var.index
            B_polys[index] = (
                B_polys[index]
                + Polynomial([FieldElement(coeff)]) * Li
            )

        for var, coeff in cons.C.items():
            index = var if isinstance(var, int) else var.index
            C_polys[index] = (
                C_polys[index]
                + Polynomial([FieldElement(coeff)]) * Li
        )
        
    # Z(t)
    Z = Polynomial([FieldElement(1)])
    for i in range(1, m + 1):
        Z = Z * Polynomial([-FieldElement(i), FieldElement(1)])

    return A_polys, B_polys, C_polys, Z
