from Ejercicio1TP1 import GaloisField
from ejercicio2_tp1 import GFPoly

gf = GaloisField(4, 0b1001)

p = GFPoly(gf, [5, 7, 2])
q = GFPoly(gf, [3, 1])

print("P =", p)
print("Q =", q)

print("\nSuma")
print(p + q)

print("\nProducto")
print(p * q)

print("\nEscalado por 5")
print(p.scale(5))