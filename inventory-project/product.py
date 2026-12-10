class Product:
    def __init__ (self, naam, aantal):
        self.naam = naam
        self.aantal = aantal

    def beschrijving(self):
        return f"{self.naam}: {self.aantal} stuks"

    def to_dict(self):
        return {"naam": self.naam, "aantal": self.aantal}

    @classmethod
    def from_dict(cls, data):
        return cls(data["naam"], data["aantal"])    