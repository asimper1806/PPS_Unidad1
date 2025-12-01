#####################################################
# Puesta en producción segura - Tareas 2, 3, 4 y 5  #
# Arturo Simón Perea                                #
#####################################################

import pytest
from Tarea_2.modulo1.funciones import esBinario

class TestTarea_2:
    #Casos de prueba para la función esBinario de la tarea 2
    def test_esBinario(self):
        assert esBinario("101010") == True
        assert esBinario("0000") == True
        assert esBinario("1") == True
        assert esBinario("0") == True
        assert esBinario("01") == True

        assert esBinario("") == False
        assert esBinario("abcde") == False
        assert esBinario("10201") == False
        assert esBinario("01/01") == False
        assert esBinario("^*1014L7|") == False

if __name__ == '__main__':
    pytest.main()

