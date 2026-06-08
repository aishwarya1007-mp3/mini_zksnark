from py_ecc.bls12_381 import pairing


def check_pairing(p1, q1, p2, q2):
    return pairing(q1, p1) == pairing(q2, p2)


def verify_kzg_pairing(commitment_minus_value,
                       proof,
                       g2,
                       g2_s_minus_z):
    lhs = pairing(g2, commitment_minus_value)
    rhs = pairing(g2_s_minus_z, proof)

    return lhs == rhs
