LIMITE_TEMPERATURA = 50

def validar_temperatura(temp):
    if temp < 0:
        print("Error: temperatura inválida")
        return False
    return True

def mostrar_estado(temp):
    if temp > LIMITE_TEMPERATURA:
        print("ALERTA")
    else:
        print("NORMAL")

temperatura = float(input("Ingrese temperatura: "))

if validar_temperatura(temperatura):
    mostrar_estado(temperatura)