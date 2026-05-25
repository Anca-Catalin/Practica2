from random import uniform
from date import DatePiata
from predictor import PredictorCerere
from motor import MotorCalculPreturiPetrom


class SimulatorStatiePetrom:

    def __init__(self):
        self.motor_preturi = MotorCalculPreturiPetrom()
        self.predictor_cerere = PredictorCerere()

    def genereaza_date_piata(self):

        indice_cerere = uniform(0.8, 1.6)

        self.predictor_cerere.adauga_observatie(indice_cerere)

        cerere_predictie = (self.predictor_cerere.estimeaza_cerere_viitoare())

        return DatePiata(
            pret_competitor_benzina_standard=uniform(6.9, 8.3),
            pret_competitor_benzina_premium=uniform(8, 8.8),

            pret_competitor_motorina_standard=uniform(7.1, 8.5),
            pret_competitor_motorina_premium=uniform(8.3, 9.9),

            procent_stoc_statie=uniform(15, 100),

            indice_trafic=uniform(0.7, 1.5),
            indice_cerere=cerere_predictie,

            factor_vreme=uniform(-1.0, 1.0),
        )

    def porneste_simulare(self):

        lista_combustibili = [
            "petrom_benzina_standard",
            "petrom_benzina_premium",
            "petrom_motorina_standard",
            "petrom_motorina_premium",
        ]

        print("=" * 70)
        print("SISTEM DINAMIC PRETURI PETROM")
        print("=" * 70)

        for iteratie in range(10):

            print(f"ITERATIA {iteratie + 1}")
            print("-" * 70)

            date_piata = self.genereaza_date_piata()

            for combustibil in lista_combustibili:
                rezultat = (self.motor_preturi
                    .calculeaza_pret_dinamic(combustibil,date_piata)
                            )

                print(
                    f"{rezultat['combustibil']} -> "
                    f"{rezultat['pret_final']} RON/L"
                )
