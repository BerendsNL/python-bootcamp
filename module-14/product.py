class Product:
    def __init__(self, naam, aantal):
        self.naam = naam
        self.aantal = aantal

    def beschrijving(self):
        return f"{self.naam}: {self.aantal} stuks op voorraad"

    def vul_bij(self, extra):
        if extra <= 0:
            print("Aantal om bij te vullen moet positief zijn.")
            return
        self.aantal += extra

# Bestaand object
pen = Product("Pen", 5)
print(pen.beschrijving())

# Twee Product-objecten
product1 = Product("Laptop", 7)
product2 = Product("Muis", 15)    

print(product1.beschrijving())
print(product2.beschrijving())

# Test: probeer ee negatief getal toe te voegen
print("\nVoor test:", product1.beschrijving())
product1.vul_bij(-5)
print("Na test met -5:", product1.beschrijving())