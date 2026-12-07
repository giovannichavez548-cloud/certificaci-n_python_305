import unittest
"""convertir grados celcius a fahrenheit"""
def celcios_a_faherenheit(celsius):
    return celsius * 9 / 5 +32
class PruebaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celcios_a_faherenheit(0),32)
    def test_temperatura_decimal(self):
        self.assertAlmostEqual(celcios_a_faherenheit(37.2),98.96)    
