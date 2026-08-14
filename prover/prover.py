import random
from field.finitefield import FieldElement
from qap.qap_builder import build_qap


def prove(r1cs):
    A_polys, B_polys, C_polys, Z= build_qap(r1cs)
    #s=FieldElement(random.randint(2,100))
    m=len(r1cs.constraints)
    while True:
        s = FieldElement.random_element()
        if Z.eval(s).value != 0:
            break

    A_s=sum((p.eval(s) * w for p, w in zip(A_polys, r1cs.witness)), FieldElement(0))
    B_s=sum((p.eval(s) * w for p, w in zip(B_polys, r1cs.witness)), FieldElement(0))
    C_s=sum((p.eval(s) * w for p, w in zip(C_polys, r1cs.witness)), FieldElement(0))

    H_s= (A_s * B_s - C_s)/Z.eval(s)


    return {
        "s": s,
        "A_s": A_s,
        "B_s": B_s,
        "C_s": C_s,
        "H_s": H_s,
        "Z_s": Z.eval(s),
    }


