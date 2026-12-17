class Product:
    def __init__(self, product_id, naam, aantal, prijs=0.0):
        self.id = product_id
        self.naam = naam
        self.aantal = aantal
        self.prijs = float(prijs)

    def get_status(self):
        if self.aantal == 0:
            return "Uitverkocht"
        elif 1 <= self.aantal <= 4:
            return "Bijna op"
        else:
            return "Op voorraad"

    def to_dict(self):
        return {
            "id": self.id,
            "naam": self.naam,
            "aantal": self.aantal,
            "prijs": self.prijs
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"],
            data["naam"],
            data["aantal"],
            data.get("prijs", 0.0)
        )