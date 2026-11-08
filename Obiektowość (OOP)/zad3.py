class Property:
    def __init__(self, area, rooms: int, price, address):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address

    def __str__(self):
        return (
            f"Adres: {self.address}\n"
            f"Powierzchnia: {self.area} m²\n"
            f"Liczba pokoi: {self.rooms}\n"
            f"Cena: {self.price} zł"
        )


class House(Property):
    def __init__(self, area, rooms: int, price, address, plot: int):
        super().__init__(area, rooms, price, address)
        self.plot = plot

    def __str__(self):
        return (
            f"DOM\n"
            f"{super().__str__()}\n"
            f"Działka: {self.plot} m²"
        )


class Flat(Property):
    def __init__(self, area, rooms: int, price, address, floor):
        super().__init__(area, rooms, price, address)
        self.floor = floor

    def __str__(self):
        return (
            f"MIESZKANIE\n"
            f"{super().__str__()}\n"
            f"Piętro: {self.floor}"
        )


house = House(150, 5, 890000, "Mikołów, ul. Leśna 7", 800)
flat = Flat(54, 3, 520000, "Katowice, ul. Mariacka 15/4", 2)

print(house)
print()
print(flat)
