#####################################################
# Puesta en producción segura - Tareas 2, 3, 4 y 5  #
# Arturo Simón Perea                                #
#####################################################

import unittest

class Tarea_2(unittest.TestCase):
    #Casos de prueba para la función esBinario de la tarea 2
    def test_esBinario(self):
        from Tarea_2.modulo1.funciones import esBinario
        self.assertTrue(esBinario("101010"))
        self.assertTrue(esBinario("0000"))
        self.assertTrue(esBinario("1"))
        self.assertTrue(esBinario("0"))
        self.assertTrue(esBinario("01"))

        self.assertFalse(esBinario(""))
        self.assertFalse(esBinario("abcde"))
        self.assertFalse(esBinario("10201"))
        self.assertFalse(esBinario("01/01"))
        self.assertFalse(esBinario("10201"))
        self.assertFalse(esBinario("^*1014L7|"))
        
if __name__ == '__main__':
    unittest.main()