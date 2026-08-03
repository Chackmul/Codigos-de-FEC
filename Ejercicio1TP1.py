class GaloisField:

    def __init__(self, m, primitive):
        self.m = m
        self.primitive = primitive
        self.size = 1 << m
        self.mask = self.size - 1

    def add(self, a, b):
        return a ^ b

    def mul(self, a, b):

        result = 0

        while b:

            if b & 1:
                result ^= a

            b >>= 1

            carry = a & (1 << (self.m - 1))

            a <<= 1

            if carry:
                a ^= self.primitive

            a &= self.mask

        return result

    def pow(self, a, n):

        result = 1

        while n:

            if n & 1:
                result = self.mul(result, a)

            a = self.mul(a, a)
            n >>= 1

        return result

    def inv(self, a):

        if a == 0:
            raise ZeroDivisionError("0 no tiene inverso")

        return self.pow(a, self.size - 2)

    def div(self, a, b):

        if b == 0:
            raise ZeroDivisionError("Division por cero")

        return self.mul(a, self.inv(b))