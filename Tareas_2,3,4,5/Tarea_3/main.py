#####################################################
# Puesta en producción segura - Tareas 2, 3, 4 y 5  #
# Arturo Simón Perea                                #
#####################################################

from modulo1.funciones import estaEnRango, estaEnLista

lista=[6,14,11,3,2,1,15,19]

if __name__ == "__main__":
    valor=int(input("Ingrese un número entre 1 y 20: "))
    if estaEnRango(valor):
        if estaEnLista(valor, lista):
            print(f"El valor {valor} está en la lista.")
        else:
            print(f"El valor {valor} no está en la lista.")
    else:
        print("El valor ingresado no está en el rango permitido.")