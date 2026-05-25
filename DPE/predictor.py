from statistics import mean
from collections import deque


class PredictorCerere:
    def __init__(self, dimensiune_istoric=24):
        self.istoric_cerere = deque(maxlen=dimensiune_istoric)

    def adauga_observatie(self, valoare_cerere):
        self.istoric_cerere.append(valoare_cerere)

    def estimeaza_cerere_viitoare(self):
        if len(self.istoric_cerere) < 3:
            return 1.0

        medie = mean(self.istoric_cerere)

        trend = (self.istoric_cerere[-1] - self.istoric_cerere[0])

        predictie = medie + (trend * 0.15)

        return max(0.7, min(1.8, predictie))