from field.finitefield import default_prime, FieldElement

from r1cs.system import R1CSSystem

from circuits.add import add_circuit
from circuits.mul import mul_circuit
from circuits.mimc import mimc_circuit

from prover.prover import prove
from verifier.verifier import verify

from qap.polynomial import Polynomial

from kzg.trusted_setup import KZGSetup
from kzg.kzg import KZG


def demo_add():
    print("\n========== ADD CIRCUIT ==========")

    r1cs = R1CSSystem(default_prime)

    x = r1cs.new_variable(3, "x")
    y = r1cs.new_variable(4, "y")
    z = r1cs.new_variable(7, "z")

    add_circuit(r1cs, x, y, z)

    print("Constraint satisfied:", r1cs.is_satisfied())

    proof = prove(r1cs)

    print("Proof generated successfully.")
    print("Verification:", verify(proof))


def demo_mul():
    print("\n========== MULTIPLICATION CIRCUIT ==========")

    r1cs = R1CSSystem(default_prime)

    x = r1cs.new_variable(5, "x")
    y = r1cs.new_variable(6, "y")
    z = r1cs.new_variable(30, "z")

    mul_circuit(r1cs, x, y, z)

    print("Constraint satisfied:", r1cs.is_satisfied())

    proof = prove(r1cs)

    print("Proof generated successfully.")
    print("Verification:", verify(proof))


def demo_mimc():
    print("\n========== MiMC CIRCUIT ==========")

    r1cs = R1CSSystem(default_prime)

    x = r1cs.new_variable(5, "x")
    k = r1cs.new_variable(7, "k")

    out = mimc_circuit(
        r1cs,
        x,
        k,
        c=3
    )

    print("Output variable:", out)
    print("Constraint satisfied:", r1cs.is_satisfied())

    proof = prove(r1cs)

    print("Proof generated successfully.")
    print("Verification:", verify(proof))


def demo_kzg():
    print("\n========== KZG POLYNOMIAL COMMITMENT ==========")

    polynomial = Polynomial([
        FieldElement(5),
        FieldElement(3),
        FieldElement(2)
    ])

    setup = KZGSetup(maxdegree=5)
    kzg = KZG(setup.srs)

    z = FieldElement(7)

    commitment = kzg.commit(polynomial)
    print("Commitment generated.")

    value, proof = kzg.open(polynomial, z)
    print("Opening proof generated.")

    # Educational verification
    assert value == polynomial.eval(z)

    print("Polynomial evaluation matches.")
    print("Evaluation point:", z.value)
    print("Polynomial value:", value.value)

    print("Educational KZG demo completed successfully.")
    
def main():

    print("=" * 60)
    print("Mini zkSNARK Demonstration")
    print("=" * 60)

    demo_add()
    demo_mul()
    demo_mimc()
    demo_kzg()

    print("\nAll demonstrations completed successfully.")


if __name__ == "__main__":
    main()
