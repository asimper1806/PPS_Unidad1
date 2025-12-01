#####################################################
# Puesta en producción segura - Tareas 2, 3, 4 y 5  #
# Arturo Simón Perea                                #
#####################################################

def estaEnRango(valor, minimo=1, maximo=20):
    # Devuelve True o False determinando que valor se encuentra entre el mínimo y el máximo.    
    try:
        num = float(valor)
    except (TypeError, ValueError):
        return False
    return minimo <= num <= maximo

def estaEnLista(valor, lista):
    # Devuelve True o False determinando si el valor está en la lista.
    return valor in lista