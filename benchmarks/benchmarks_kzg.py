import csv
import time
import random

from field.finitefield import FieldElement
from qap.polynomial import Polynomial

from kzg.trusted_setup import KZGSetup
from kzg.kzg import KZG


DEGREES = [256, 1024, 4096, 16384]


def random_polynomial(degree):
    coeffs = [
        FieldElement(random.randint(1, 100000))
        for _ in range(degree)
    ]
    return Polynomial(coeffs)


def benchmark():

    results = []

    for degree in DEGREES:

        print(f"Benchmarking degree {degree}")

        poly = random_polynomial(degree)

        setup = KZGSetup(degree)
        srs = setup.srs

        kzg = KZG(srs)

        z = FieldElement(random.randint(2, 100))

        start = time.perf_counter()
        commitment = kzg.commit(poly)
        commit_time = (
            time.perf_counter() - start
        ) * 1000

        start = time.perf_counter()
        value, proof = kzg.open(poly, z)
        open_time = (
            time.perf_counter() - start
        ) * 1000

        start = time.perf_counter()
        verified = kzg.verify(
            commitment,
            z,
            value,
            proof
        )
        verify_time = (
            time.perf_counter() - start
        ) * 1000

        if not verified:
            raise Exception(
                f"Verification failed for degree {degree}"
            )

        proof_size = 48

        results.append([
            degree,
            round(commit_time, 4),
            round(open_time, 4),
            round(verify_time, 4),
            proof_size
        ])

    with open(
        "benchmarks/benchmark_results.csv",
        "w",
        newline=""
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            "degree",
            "commit_ms",
            "open_ms",
            "verify_ms",
            "proof_size"
        ])

        writer.writerows(results)

    print("Benchmark complete")


if __name__ == "__main__":
    benchmark()
