#####################################################
# Puesta en producción segura - Tareas 2, 3, 4 y 5  #
# Arturo Simón Perea                                #
#####################################################

import unittest

class Tarea_3(unittest.TestCase):
    #Casos de prueba para la función estaEnRango
    def test_estaEnRango(self):
        from Tarea_3.modulo1.funciones import estaEnRango
        self.assertTrue(estaEnRango(1))
        self.assertTrue(estaEnRango(10))
        self.assertTrue(estaEnRango(20))
        self.assertTrue(estaEnRango(15.5))

        self.assertFalse(estaEnRango(0))
        self.assertFalse(estaEnRango(21))
        self.assertFalse(estaEnRango(-5))
        self.assertFalse(estaEnRango("a"))
        self.assertFalse(estaEnRango(None))
        self.assertFalse(estaEnRango("ho/a"))

    #Casos de prueba para la función estaEnLista
    def test_estaEnLista(self):
        from Tarea_3.modulo1.funciones import estaEnLista
        lista=[6,14,11,3,2,1,15,19]
        self.assertTrue(estaEnLista(6, lista))
        self.assertTrue(estaEnLista(1, lista))
        self.assertTrue(estaEnLista(19, lista))

        self.assertFalse(estaEnLista(0, lista))
        self.assertFalse(estaEnLista(20, lista))
        self.assertFalse(estaEnLista(-3, lista))
        self.assertFalse(estaEnLista("a", lista))
        self.assertFalse(estaEnLista(None, lista))

if __name__ == '__main__':
    unittest.main()