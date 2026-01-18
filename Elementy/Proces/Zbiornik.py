from element import Proces


class Zbiornik(Proces):
    def __init__(self, max_volume):
        super().__init__()
        self.max_volume = max_volume
        self.volume = max_volume * 0.5  # start 50%

    def add_water(self, amount):
        self.volume = min(self.max_volume, self.volume + amount)

    def remove_water(self, amount):
        self.volume = max(0, self.volume - amount)
