from Elementy.element import Proces


class Zbiornik(Proces):
    def __init__(self, max_volume=500000):
        super().__init__()
        self.max_volume = max_volume
        self.volume = max_volume

    def add_water(self, amount):
        self.volume = min(self.max_volume, self.volume + amount)

    def remove_water(self, amount):
        self.volume = max(0, self.volume - amount)

    @property
    def current_volume(self):
        return self.volume

    @property
    def current_volume_percentage(self):
        return self.volume / self.max_volume * 100
