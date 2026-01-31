# Programa para calcular el promedio semanal del clima
# Usando Programación Tradicional (funciones)

def ingresar_temperaturas():
    """
    Función que pide al usuario ingresar las temperaturas
    de los 7 días de la semana y las guarda en una lista.
    """
    temperaturas = []
    
    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        temperaturas.append(temp)
    
    return temperaturas


def calcular_promedio(temperaturas):
    """
    Función que recibe una lista de temperaturas
    y calcula el promedio semanal.
    """
    suma = sum(temperaturas)
    promedio = suma / len(temperaturas)
    return promedio


# Programa principal
print("CÁLCULO DEL PROMEDIO SEMANAL DEL CLIMA")

temps = ingresar_temperaturas()
promedio_semanal = calcular_promedio(temps)

print(f"El promedio semanal de temperatura es: {promedio_semanal:.2f} °C")
