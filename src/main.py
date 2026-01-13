# Lógica de la Calculadora de Turnos
cola_turnos = ["Ana", "Pedro", "Luis"]

def atender_siguiente():
    if cola_turnos:
        cliente = cola_turnos.pop(0)
        return f"Atendiendo a: {cliente}"
    return "No hay más turnos en espera."

print("--- Gestión de Turnos v1.0 ---")
print(atender_siguiente())
print(f"Quedan {len(cola_turnos)} personas en espera.")
print("------------------------------")