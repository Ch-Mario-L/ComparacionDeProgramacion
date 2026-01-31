# Programa para calcular el promedio semanal del clima
# Usando Programación Orientada a Objetos (POO)

class Clima:
    """
    Clase que representa la información del clima semanal.
    Aquí se aplica ENCAPSULAMIENTO, ya que las temperaturas
    se manejan como un atributo interno de la clase.
    """
    
    def __init__(self):
        # Atributo privado (encapsulamiento)
        self.__temperaturas = []

    def ingresar_temperaturas(self):
        """
        Método para ingresar las temperaturas diarias
        de los 7 días de la semana.
        """
        for dia in range(1, 8):
            temp = float(input(f"Ingrese la temperatura del día {dia}: "))
            self.__temperaturas.append(temp)

    def calcular_promedio(self):
        """
        Método que calcula y devuelve el promedio semanal.
        """
        return sum(self.__temperaturas) / len(self.__temperaturas)


# Clase hija (HERENCIA)
class ClimaSemanal(Clima):
    """
    Esta clase hereda de Clima.
    Se usa para mostrar el resultado final.
    """
    
    def mostrar_promedio(self):
        promedio = self.calcular_promedio()
        print(f"El promedio semanal de temperatura es: {promedio:.2f} °C")


# Programa principal
print("CÁLCULO DEL PROMEDIO SEMANAL DEL CLIMA (POO)")

clima = ClimaSemanal()
clima.ingresar_temperaturas()
clima.mostrar_promedio()
