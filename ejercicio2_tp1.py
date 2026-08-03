class GFPoly:
    def __init__(self, gf, coef):
        """
        gf: instancia de GaloisField
        coef: lista de coeficientes [a_n, ..., a_0]
        """

        self.gf = gf
        self.coef = list(coef)

        # Validar coeficientes
        for c in self.coef:
            if c < 0 or c >= gf.size:
                raise ValueError("Coeficiente fuera del campo.")

        # Eliminar ceros a la izquierda
        while len(self.coef) > 1 and self.coef[0] == 0:
            self.coef.pop(0)

    def grado(self):
        return len(self.coef) - 1

    def es_cero(self):
        return len(self.coef) == 1 and self.coef[0] == 0

    def __str__(self):
        return str(self.coef)

    def __eq__(self, other):
        return self.coef == other.coef

    # --------------------------
    # SUMA
    # --------------------------

    def __add__(self, other):

        a = self.coef[:]
        b = other.coef[:]

        # Igualar longitudes
        while len(a) < len(b):
            a.insert(0, 0)

        while len(b) < len(a):
            b.insert(0, 0)

        resultado = []

        for x, y in zip(a, b):
            resultado.append(self.gf.add(x, y))

        return GFPoly(self.gf, resultado)

    # --------------------------
    # ESCALADO
    # --------------------------

    def scale(self, escalar):

        resultado = []

        for c in self.coef:
            resultado.append(self.gf.mul(c, escalar))

        return GFPoly(self.gf, resultado)

    # --------------------------
    # PRODUCTO
    # --------------------------

    def __mul__(self, other):

        grado = self.grado() + other.grado()

        resultado = [0] * (grado + 1)

        for i, a in enumerate(self.coef):

            for j, b in enumerate(other.coef):

                pos = i + j

                producto = self.gf.mul(a, b)

                resultado[pos] = self.gf.add(
                    resultado[pos],
                    producto
                )

        return GFPoly(self.gf, resultado)