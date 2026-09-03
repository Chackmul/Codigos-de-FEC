class GaloisField:

    def __init__(self, m, primitive):
        self.m = m #grado del campo
        self.primitive = primitive
        self.size = 1 << m #2^m
        self.mask = self.size - 1 #2^m - 1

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
            raise ZeroDivisionError("0 no tiene inverso") #no tiene inverso multiplicativo

        return self.pow(a, self.size - 2)

    def div(self, a, b):

        if b == 0:
            raise ZeroDivisionError("Division por cero")

        return self.mul(a, self.inv(b))
    
    # ------------------------------------------------------
    # VECTOR * MATRIZ
    # ------------------------------------------------------

    def vector_matriz(self, vector, matriz):

        filas = len(matriz)
        columnas = len(matriz[0])

        if len(vector) != filas:
            raise ValueError(
                "Dimensiones incompatibles"
            )

        resultado = []

        for j in range(columnas):

            suma = 0

            for i in range(filas):

                producto = self.mul(
                    vector[i],
                    matriz[i][j]
                )

                suma = self.add(
                    suma,
                    producto
                )

            resultado.append(suma)

        return resultado

    # ------------------------------------------------------
    # MATRIZ * MATRIZ
    # ------------------------------------------------------

    def matriz_matriz(self, A, B):

        filas_A = len(A)
        columnas_A = len(A[0])

        filas_B = len(B)
        columnas_B = len(B[0])

        if columnas_A != filas_B:
            raise ValueError(
                "Dimensiones incompatibles"
            )

        resultado = []

        for i in range(filas_A):

            fila = []

            for j in range(columnas_B):

                suma = 0

                for k in range(columnas_A):

                    producto = self.mul(
                        A[i][k],
                        B[k][j]
                    )

                    suma = self.add(
                        suma,
                        producto
                    )

                fila.append(suma)

            resultado.append(fila)

        return resultado

    # ------------------------------------------------------
    # PESO DE HAMMING
    # ------------------------------------------------------

    def peso_hamming(self, vector):

        return sum(
            1 for x in vector
            if x != 0
        )
