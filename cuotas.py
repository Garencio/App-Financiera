
sueldo = 920000

cuota_cmr = 130000
cuota_mach = 100000
cuota_tenpo = 200000
cuota_santander = 30000

total_mes = cuota_cmr + cuota_mach + cuota_tenpo + cuota_santander

print(f"El total de las cuotas es: {total_mes}"
      f"\nEl sueldo restante es: {sueldo - total_mes}"
      f"\nEl porcentaje del sueldo que se va en cuotas es: {total_mes / sueldo * 100:.2f}%")

montos = [cuota_cmr, cuota_mach, cuota_tenpo, cuota_santander]

total = 0

for monto in montos:
    total += monto
    print(f"El total acumulado es: {total}")

print(f"El total acumulado final es: {total}")

print(sum(montos))

cuota = {
    "comercio": "Falabella",
    "monto": 130000,
    "pagadas": 3,
    "totales": 12,
}

print(f"{cuota['comercio']}: voy en la cuota {cuota['pagadas']} de {cuota['totales']}")
restante = cuota['monto'] * (cuota['totales'] - cuota['pagadas'])
print(f"Me falta pagar: {restante}")


cuotas = [
    {"comercio": "Falabella", "monto": 130000, "pagadas": 3, "totales": 12, "dia_pago": 15},
    {"comercio": "Mach", "monto": 100000, "pagadas": 2, "totales": 10, "dia_pago": 20},
    {"comercio": "Tenpo", "monto": 200000, "pagadas": 5, "totales": 20, "dia_pago": 25},
    {"comercio": "Santander", "monto": 30000, "pagadas": 1, "totales": 6, "dia_pago": 5},
]

def proxima_a_vencer(cuotas):
    cuotas_ordenadas = sorted(cuotas, key=lambda c: c['dia_pago'])
    return cuotas_ordenadas[0]

print(proxima_a_vencer(cuotas))
print(f"La proxima cuota a vencer es de {proxima_a_vencer(cuotas)['comercio']} el dia {proxima_a_vencer(cuotas)['dia_pago']}")

mes_total = 0
deuda_restante = 0

for c in cuotas:
    mes_total += c['monto']
    deuda_restante += c['monto'] * (c['totales'] - c['pagadas'])
    print(f"{c['comercio']}: voy en la cuota {c['pagadas']} de {c['totales']}")
    print(f"Me falta pagar: {deuda_restante}")
    print(f"El total acumulado es: {mes_total}")