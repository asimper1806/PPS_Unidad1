#####################################################
# Puesta en producción segura - Tareas 2, 3, 4 y 5  #
# Arturo Simón Perea                                #
#####################################################

def esBinario(binario):
    # Devuelve True o False si la cadena de caracteres contiene un número binario válido
    if not binario:  
        return False
    for num in binario:
        if num not in ['0', '1']:
            return False
    return True

def convierteBinarioADecimal(binario):
    #Esta función convierte un número binario a decimal
    #Primero comprobamos si el número es binario
    if not esBinario(binario):
        raise ValueError("La cadena proporcionada no es un número binario válido.")
    else:
        decimal = 0
        longitud = len(binario)
        for i in range(longitud):
            bit = int(binario[longitud - 1 - i])
            decimal += bit * (2 ** i)
        return decimal