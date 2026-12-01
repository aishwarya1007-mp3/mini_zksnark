# mini-zkSNARK
### An Educational Implementation of a zkSNARK Pipeline in Python

**mini-zkSNARK** is a simplified, modular implementation of the fundamental components behind Zero-Knowledge Succinct Non-Interactive Arguments of Knowledge (zkSNARKs).

The project explores how arithmetic computations can be represented as constraints, transformed into polynomial equations, and verified using algebraic techniques. It also implements a separate KZG polynomial commitment scheme using elliptic curves and bilinear pairings.

The primary goal is to understand the mathematical foundations and internal workings of zkSNARKs through a practical implementation rather than relying entirely on existing cryptographic frameworks.

---

## Overview

Zero-Knowledge Proofs allow a prover to convince a verifier that a statement is true without revealing the underlying information.

zkSNARKs extend this concept by providing succinct proofs that can be verified efficiently.

This project explores the major building blocks involved in constructing such systems:

- Finite field arithmetic
- Arithmetic circuit construction
- Rank-1 Constraint Systems (R1CS)
- Quadratic Arithmetic Programs (QAP)
- Polynomial operations and interpolation
- KZG polynomial commitments
- Elliptic curve operations and bilinear pairings
- Simplified proof generation and verification

## Architecture

The project follows this general structure:

```text
       Arithmetic Circuit
               |
               v
             R1CS
               |
               v
              QAP
               |
               v
       Simplified Prover
               |
               v
       Algebraic Verifier
```

The KZG polynomial commitment scheme is implemented as a separate component:

```text
       Polynomial
            |
            v
      Trusted Setup
            |
            v
         Commit
            |
            v
          Open
            |
            v
    Pairing Verification
```

The QAP proving pipeline and KZG commitment component are not yet integrated into a single cryptographic zkSNARK protocol.

## Features

### 1. Finite Field Arithmetic
Implemented in `field/`.

- Modular addition and subtraction
- Multiplication and division
- Multiplicative inverses
- Modular exponentiation
- Random field element generation

The implementation uses the default prime:

[p=2^{61}-1]

### 2. Arithmetic Circuits
Implemented in `circuits/`.

Includes:
- Addition circuit
- Multiplication circuit
- MiMC-inspired arithmetic circuit

These circuits demonstrate how computations can be represented through arithmetic constraints.

### 3. Rank-1 Constraint System (R1CS)
Implemented in `r1cs/`.

- Variable management
- Linear combinations
- Constraint construction
- Witness generation and storage
- Constraint satisfaction checking

Each constraint follows:
multiplicative relation across matrices A, B, and C:
\((A_{i}\cdot w)\times (B_{i}\cdot w)=(C_{i}\cdot w)\)

### 4. Quadratic Arithmetic Programs (QAP)
Implemented in `qap/`.

- Polynomial representation
- Polynomial evaluation
- Addition and multiplication
- Lagrange interpolation
- R1CS-to-QAP conversion
- Vanishing polynomial construction

The QAP builder transforms R1CS constraints into polynomial representations that can be used to express the computation as a polynomial identity.

### 5. KZG Polynomial Commitments
Implemented in `kzg/`.

- Trusted setup
- Structured Reference String (SRS) generation
- Polynomial commitment
- Polynomial opening proofs
- Pairing-based verification

Uses the BLS12-381 elliptic curve through `py_ecc`.

### 6. Prover and Verifier

The simplified prover evaluates the QAP polynomials at a randomly selected field element and computes the quotient evaluation.

The verifier checks the algebraic identity:

\[
A(s)B(s)=C(s)+H(s)Z(s)
\]

This demonstrates the underlying QAP verification relation.

**Note:** This is an educational algebraic proving procedure, not a complete zero-knowledge proof protocol. It does not currently provide cryptographic zero-knowledge or soundness guarantees.

---

## Project Structure

```text
mini-zksnark/
│
├── field/
│   └── finitefield.py
│
├── circuits/
│   ├── add.py
│   ├── mul.py
│   └── mimc.py
│
├── r1cs/
│   ├── variable.py
│   ├── linear_combination.py
│   ├── constraint.py
│   └── system.py
│
├── qap/
│   ├── lagrange.py
│   ├── polynomial.py
│   └── qap_builder.py
│
├── kzg/
│   ├── kzg.py
│   ├── trustedsetup.py
│   └── pairing_util.py
│
├── prover/
│   └── prover.py
│
├── verifier/
│   └── verifier.py
│
├── tests/
│
├── benchmarks/
│
├── main.py
├── README.md
└── requirements.txt
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| `py_ecc` | Elliptic curve and pairing operations |
| BLS12-381 | Pairing-friendly elliptic curve |
| Finite field arithmetic | Algebraic computations |
| Pytest | Testing |
| Matplotlib | Benchmark visualization |

## Installation

Clone the repository:

```bash
git clone https://github.com/aishwarya1007-mp3/mini-zksnark.git
```

Navigate into the project:

```bash
cd mini-zksnark
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

If you do not have a requirements file yet, install the main dependencies:

```bash
pip install py-ecc pytest matplotlib
```

## Running the Project

Run the main demonstration:

```bash
python3 main.py
```

Run the test suite:

```bash
python3 -m pytest -q
```

Run the KZG benchmarks, if the benchmark scripts are available:

```bash
python3 benchmarks/benchmark_kzg.py
```

Generate benchmark visualizations:

```bash
python3 benchmarks/plot_benchmarks.py
```

## Example

Consider a simple multiplication computation:

\[
z=x\times y
\]

Let:

\[
x=3,\qquad y=4
\]

The expected output is:

\[
z=12
\]

The computation is represented as an R1CS constraint:

\[
(x)(y)=z
\]

The witness is:

\[
w=[1,3,4,12]
\]

The constraint is satisfied because:

\[
3\times4=12
\]

The QAP transformation expresses this computation through polynomials. The simplified prover evaluates the resulting polynomial relation at a random field element, and the verifier checks whether the algebraic identity holds.

This demonstrates the basic progression from an arithmetic computation to an algebraic verification procedure.

## Learning Outcomes

Through this project, I explored:

- Implementing finite field arithmetic from scratch.
- Translating arithmetic operations into R1CS constraints.
- Understanding the relationship between R1CS and QAP.
- Implementing polynomial interpolation and evaluation.
- Understanding trusted setups and polynomial commitments.
- Working with elliptic curves and bilinear pairings.
- Exploring the mathematical foundation of succinct verification.

## Limitations and Future Work

This project is an educational prototype and does not implement a complete production-ready zkSNARK.

Potential improvements include:

- Integrating KZG commitments into the QAP prover and verifier.
- Implementing a complete pairing-based proving protocol.
- Adding cryptographic zero-knowledge mechanisms.
- Exploring Groth16 and PLONK.
- Implementing FFT-based polynomial operations.
- Optimizing elliptic curve operations.
- Exploring a Rust implementation.

## References

1. Kate, Zaverucha, and Goldberg. *Constant-Size Commitments to Polynomials and Their Applications* (2010).
2. Jens Groth. *On the Size of Pairing-Based Non-interactive Arguments* (2016).
3. Vitalik Buterin. [An Introduction to zk-SNARKs](https://vitalik.eth.limo/general/2021/01/26/snarks.html).
4. [py_ecc Documentation](https://py-ecc.readthedocs.io/).
5. [arkworks Documentation](https://arkworks.rs/).

## Author

**Aishwarya Gadhave**

Computer Engineering Student | Interested in Cryptography, Algorithms and Machine Learning.

GitHub: [@aishwarya1007-mp3](https://github.com/aishwarya1007-mp3)

---

*Built as an educational exploration of zero-knowledge cryptography and the mathematical foundations of zkSNARKs.*
