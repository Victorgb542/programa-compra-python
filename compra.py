    productos = [
    {"nombre": "Cuaderno",
     "precio": 5000, "cantidad": 2},
     {"nombre": "Lápiz",
      "precio": 2000, "cantidad": 3}
]
def calcular_subtotal(precio, cantidad):
    return precio * cantidad

total = 0

for producto in productos:
    nombre = producto["nombre"]
    precio = producto["precio"]
    cantidad = producto["cantidad"]

    if precio < 0 or cantidad <= 0 or type(cantidad) != int:
        print("Producto inválido")
        continue

    subtotal = calcular_subtotal(precio, cantidad)
    total = total + subtotal

    print(nombre, subtotal)

print("Total de compra:", total)
