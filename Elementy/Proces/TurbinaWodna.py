from Elementy.element import Opoznienie, Proces


class TurbinaWodna(Proces):
    def __init__(self, Tw=3.0, Kq=0.01, Tz=0.5):
        super().__init__()
        self.lag = Opoznienie(Tw)
        self.moment = 0.0
        self.Kq = Kq
        self.Tz = Tz
        self.prevflow = 0.0

    def update(self, flow, dt):
        # Wzory na moment turbiny wysoko-spadkowej, do poprawy (Aspekt matematyczny wykonany z narzędziem GenAI)
        Q = self.lag.update(flow, dt)
        Qd = (Q - self.prevflow) / dt
        self.prevflow = Q

        # Oblicznie momentu turbiny wysoko-spadowej
        self.moment = self.Kq * (Q - self.Tz * Qd)
        return self.moment
