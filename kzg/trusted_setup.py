import random

from py_ecc.bls12_381 import G1, G2, add, multiply, curve_order
from ..field import Fieldelement

class KZGSetup:
    def init(self, max_degree):
        self.max_degree=max_degree
        self.s=self._generate_secret()


        def _generate_srs(self):
            g1_powers= []

            current_power=1

            for _ in range (self.ma)


# generate srs
#