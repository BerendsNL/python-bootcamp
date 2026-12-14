import unittest
from inventory_aangepast import voeg_product_toe_logica


class TestVoorraadLogica(unittest.TestCase):

    def test_nieuw_product_toevoegen(self):
        producten = []
        voeg_product_toe_logica(producten, "Laptop", 10)
        self.assertEqual(len(producten), 1)
        self.assertEqual(producten[0], {"naam": "Laptop", "aantal": 10})
        
    def test_bestaande_voorraad_verhogen(self):
        producten = [{"naam": "Laptop", "aantal": 10}]
        voeg_product_toe_logica(producten, "Laptop", 5)
        self.assertEqual(len(producten), 1)
        self.assertEqual(producten[0]["aantal"], 15)
        
    def test_negatief_aantal_afwijzen(self):
        producten = []
        with self.assertRaises(ValueError):
            voeg_product_toe_logica(producten, "Muis", -3)        
            
if __name__ == "__main__":
    unittest.main()