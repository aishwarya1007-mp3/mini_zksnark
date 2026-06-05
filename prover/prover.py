import random
from field import FieldElement
from qap.qap_builder import build_qap

def prove (r1cS):
    A_polys, B_polys, C_polys, Z= build_qap(r1cs)
    s=FieldElement(random.randint(2,100))

    A_s=sum(p.eval(s) * w for p, w in zip(A_polys, r1cs.witness))
    B_s=sum(p.eval(s) * w for p, w in zip(B_polys, r1cs.witness))
    C_s=sum(p.eval(s) * w for p, w in zip(C_polys, r1cs,witness))

    H_s= (A_s * B_s - C_s)/Z.eval(s)

    return {
        "s": s,
        "A_s": A_s,
        "B_s": B_s,
        "C_s": C_s,
        "H_s": H_s,
        "Z_s": Z.eval(s),
    }