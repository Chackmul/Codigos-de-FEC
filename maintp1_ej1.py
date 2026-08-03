from Ejercicio1TP1 import GaloisField

# Campo GF(2^4) con polinomio primitivo x^4 + x^3 + 1
gf = GaloisField(4, 0b1001)

print("=" * 50)
print("PRUEBA DE LA CLASE GALOISFIELD")
print("=" * 50)

# -----------------------------
# SUMA
# -----------------------------
print("\n1) SUMA")
a = 5
b = 7
print(f"{a} + {b} = {gf.add(a, b)}")

# -----------------------------
# PRODUCTO
# -----------------------------
print("\n2) PRODUCTO")
print(f"{a} * {b} = {gf.mul(a, b)}")

# -----------------------------
# POTENCIA
# -----------------------------
print("\n3) POTENCIA")
print(f"{a}^3 = {gf.pow(a, 3)}")

# -----------------------------
# INVERSO
# -----------------------------
print("\n4) INVERSO MULTIPLICATIVO")

for i in range(1, 16):
    inv = gf.inv(i)
    producto = gf.mul(i, inv)
    print(f"Inverso({i:2}) = {inv:2}   -> {i} * {inv} = {producto}")

# -----------------------------
# DIVISION
# -----------------------------
print("\n5) DIVISION")
print(f"{a} / {b} = {gf.div(a, b)}")

# Verificación
resultado = gf.div(a, b)
print(f"({a}/{b}) * {b} = {gf.mul(resultado, b)}")

# -----------------------------
# POTENCIA 15
# -----------------------------
print("\n6) VERIFICAR a^15 = 1")

for i in range(1, 16):
    print(f"{i:2}^15 = {gf.pow(i,15)}")

# -----------------------------
# NEUTRO MULTIPLICATIVO
# -----------------------------
print("\n7) VERIFICAR a * 1 = a")

ok = True

for i in range(16):
    if gf.mul(i,1) != i:
        ok = False
        print("Error con", i)

if ok:
    print("Correcto")

# -----------------------------
# PRODUCTO POR CERO
# -----------------------------
print("\n8) VERIFICAR a * 0 = 0")

ok = True

for i in range(16):
    if gf.mul(i,0) != 0:
        ok = False
        print("Error con", i)

if ok:
    print("Correcto")

print("\nTodas las pruebas finalizaron.")