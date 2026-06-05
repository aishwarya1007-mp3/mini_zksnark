def verify(proof):
    left = proof["A_s"] * proof["B_s"]
    right = proof["C_s"] + proof["H_s"] * proof["Z_s"]
    return left == right
