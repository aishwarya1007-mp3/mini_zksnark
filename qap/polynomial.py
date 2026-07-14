from field.finitefield import FieldElement

class Polynomial:

    def __init__(self, coeffs):
        self.coeffs = coeffs

    def eval(self, x):
        if not isinstance(x, FieldElement):
            raise TypeError("x must be a FieldElement")

        result = FieldElement(0, x.p)
        power = FieldElement(1, x.p)

        for coeff in self.coeffs:
            result += coeff * power
            power *= x

        return result

    def __add__(self, other):
        n = max(len(self.coeffs), len(other.coeffs))
        new = []

        for i in range(n):
            a = (
                self.coeffs[i]
                if i < len(self.coeffs)
                else FieldElement(0)
            )

            b = (
                other.coeffs[i]
                if i < len(other.coeffs)
                else FieldElement(0)
            )

            new.append(a + b)

        return Polynomial(new)

    def __sub__(self, other):
        n = max(len(self.coeffs), len(other.coeffs))
        new = []

        for i in range(n):
            a = (
                self.coeffs[i]
                if i < len(self.coeffs)
                else FieldElement(0)
            )

            b = (
                other.coeffs[i]
                if i < len(other.coeffs)
                else FieldElement(0)
            )

            new.append(a - b)

        return Polynomial(new)

    def __mul__(self, other):

        # Polynomial × FieldElement
        if isinstance(other, FieldElement):
            return Polynomial([
                coeff * other
                for coeff in self.coeffs
            ])

        # Polynomial × Polynomial
        if isinstance(other, Polynomial):

            res = [
                FieldElement(0)
                for _ in range(
                    len(self.coeffs)
                    + len(other.coeffs)
                    - 1
                )
            ]

            for i, a in enumerate(self.coeffs):
                for j, b in enumerate(other.coeffs):
                    res[i + j] = res[i + j] + (a * b)

            return Polynomial(res)

        raise TypeError(
            "Polynomial can only be multiplied by Polynomial or FieldElement"
        )

    def __rmul__(self, other):
        if isinstance(other, FieldElement):
            return self * other

        return NotImplemented

    def divide_by_linear(self, z):

        n = len(self.coeffs) - 1

        if n <= 0:
            return Polynomial([FieldElement(0)])

        quotient = [FieldElement(0)] * n

        quotient[n - 1] = self.coeffs[n]

        for i in range(n - 2, -1, -1):
            quotient[i] = (
                self.coeffs[i + 1]
                + quotient[i + 1] * z
            )

        return Polynomial(quotient)

    def __repr__(self):
        return f"Polynomial({self.coeffs})"