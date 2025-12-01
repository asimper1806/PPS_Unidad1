#####################################################
# Puesta en producción segura - Tareas 2, 3, 4 y 5  #
# Arturo Simón Perea                                #
#####################################################

from modulo1.funciones import convierteBinarioADecimal

if __name__ == "__main__":
    num_bin=input("Introduce un número en binario:")
    num_dec=convierteBinarioADecimal(num_bin)
    print(f"El número decimal es: {num_dec}")