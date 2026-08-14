from py_ecc.bls12_381 import (
    G1,
    add,
    multiply,
    neg
)

from qap.polynomial import Polynomial
from kzg.pairing_util import verify_kzg_pairing


class KZG:

    def __init__(self, srs):
        self.srs = srs

    def commit(self, polynomial):

        if not isinstance(polynomial, Polynomial):
            raise TypeError("Expected a Polynomial")

        if not polynomial.coeffs:
            raise ValueError("Polynomial cannot be empty")

        if len(polynomial.coeffs) > len(self.srs["g1_powers"]):
            raise ValueError(
                "Polynomial degree exceeds SRS size"
            )

        commitment = None

        for coeff, g1_power in zip(
            polynomial.coeffs,
            self.srs["g1_powers"]
        ):
            term = multiply(
                g1_power,
                coeff.value
            )

            if commitment is None:
                commitment = term
            else:
                commitment = add(
                    commitment,
                    term
                )

        return commitment

    def open(self, polynomial, z):

        y = polynomial.eval(z)

        numerator = polynomial - Polynomial([y])

        quotient = numerator.divide_by_linear(z)

        proof = self.commit(quotient)

        return y, proof

    def verify(
        self,
        commitment,
        z,
        y,
        proof
    ):

        y_g1 = multiply(
            G1,
            y.value
        )

        commitment_minus_value = add(
            commitment,
            neg(y_g1)
        )

        g2_s_minus_z = add(
            self.srs["g2_s"],
            neg(
                multiply(
                    self.srs["g2"],
                    z.value
                )
            )
        )

        return verify_kzg_pairing(
            commitment_minus_value,
            proof,
            self.srs["g2"],
            g2_s_minus_z
        )