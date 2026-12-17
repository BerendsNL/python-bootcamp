import unittest

from inventory import Product, voeg_product_toe_logica


class TestVoorraadLogica(unittest.TestCase):

    def test_nieuw_product_toevoegen(self):
        producten = [Product(1, "Laptop", 7, 799.00)]
        voeg_product_toe_logica(producten, "Muis", 10, 9.99)

        self.assertEqual(len(producten), 2)
        self.assertEqual(producten[1].id, 2)
        self.assertEqual(producten[1].naam, "Muis")
        self.assertEqual(producten[1].aantal, 10,)
        self.assertEqual(producten[1].prijs, 9.99)

    def test_bestaande_voorraad_verhogen(self):
        producten = [Product(1, "Laptop", 7, 799.00)]
        voeg_product_toe_logica(producten, "laptop", 3, 799.00)

        self.assertEqual(len(producten), 1)
        self.assertEqual(producten[0].aantal, 10)
        self.assertEqual(producten[0].prijs, 799.00)

    def test_negatief_aantal_afwijzen(self):
        producten = [Product(1, "Laptop", 7, 799.00)]
        with self.assertRaises(ValueError):
            voeg_product_toe_logica(producten, "Monitor", -5, 160.00)

    def test_negatieve_prijs_afwijzen(self):
        producten = [Product(1, "Laptop", 7, 799.00)]
        with self.assertRaises(ValueError):
            voeg_product_toe_logica(producten, "Monitor", 5, -10.00)

    def test_ongeldig_type_aantal_afwijzen(self):
        producten = []
        with self.assertRaises(ValueError):
            voeg_product_toe_logica(producten, "Toetsenbord", "vijf", 14.99)        

    def test_lege_productnaam_afwijzen(self):
        producten = []
        with self.assertRaises(ValueError):
            voeg_product_toe_logica(producten, "    ", 5, 14.99)

if __name__ == "__main__":
    unittest.main()            