#####################################################
# Puesta en producción segura - Tareas 2, 3, 4 y 5  #
# Arturo Simón Perea                                #
#####################################################

import pytest
from Tarea_3.modulo1.funciones import estaEnRango, estaEnLista

class TestTarea_3:
    #Casos de prueba para la función estaEnRango
    def test_estaEnRango(self):
        assert estaEnRango(1) == True
        assert estaEnRango(10) == True
        assert estaEnRango(20) == True
        assert estaEnRango(15.5) == True

        assert estaEnRango(0) == False
        assert estaEnRango(21) == False
        assert estaEnRango(-5) == False
        assert estaEnRango("a") == False
        assert estaEnRango(None) == False
        assert estaEnRango("ho/a") == False
    
    #Casos de prueba para la función estaEnLista
    def test_estaEnLista(self):
        lista=[6,14,11,3,2,1,15,19]
        assert estaEnLista(6, lista) == True
        assert estaEnLista(1, lista) == True
        assert estaEnLista(19, lista) == True

        assert estaEnLista(0, lista) == False
        assert estaEnLista(20, lista) == False
        assert estaEnLista(-3, lista) == False
        assert estaEnLista("a", lista) == False
        assert estaEnLista(None, lista) == False

if __name__ == '__main__':
    pytest.main()