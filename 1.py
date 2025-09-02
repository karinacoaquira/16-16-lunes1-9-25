precio = 9000

descuento_porcentaje = 10

descuento = int(precio * descuento_porcentaje / 100)

precio_final = int(precio - descuento)

print(f"Precio original: S/ {precio}")
print(f"Descuento (10%): S/ {descuento}")
print(f"Precio final: S/ {precio_final}")
