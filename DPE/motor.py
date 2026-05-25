from datetime import datetime
from date import CombustibilPetrom


class MotorCalculPreturiPetrom:

    def __init__(self):

        self.combustibili_petrom = {
            "petrom_benzina_standard": CombustibilPetrom(
                denumire="Petrom Benzina Standard",
                pret_baza=7.10,
                marja_minima=0.20,
                marja_maxima=1.20,
            ),

            "petrom_benzina_premium": CombustibilPetrom(
                denumire="Petrom Benzina Premium",
                pret_baza=7.85,
                marja_minima=0.30,
                marja_maxima=1.50,
            ),

            "petrom_motorina_standard": CombustibilPetrom(
                denumire="Petrom Motorina Standard",
                pret_baza=7.35,
                marja_minima=0.25,
                marja_maxima=1.30,
            ),

            "petrom_motorina_premium": CombustibilPetrom(
                denumire="Petrom Motorina Premium",
                pret_baza=8.05,
                marja_minima=0.35,
                marja_maxima=1.60,
            ),
        }

    def calculeaza_pret_dinamic(self,tip_combustibil,date_piata):

        combustibil = self.combustibili_petrom[tip_combustibil]

        pret_final = combustibil.pret_baza

        ajustare_cerere = (date_piata.indice_cerere - 1.0) * 0.60

        pret_final += ajustare_cerere

        ajustare_trafic = (date_piata.indice_trafic - 1.0) * 0.35

        pret_final += ajustare_trafic

        if date_piata.procent_stoc_statie < 30:
            pret_final += 0.45

        elif date_piata.procent_stoc_statie < 50:
            pret_final += 0.20

        else:
            pret_final -= 0.05


        ajustare_vreme = (date_piata.factor_vreme * 0.10)

        pret_final += ajustare_vreme

        pret_minim = (
            combustibil.pret_baza +
            combustibil.marja_minima
        )

        pret_maxim = (
            combustibil.pret_baza +
            combustibil.marja_maxima
        )

        pret_final = max(pret_final, pret_minim)
        pret_final = min(pret_final, pret_maxim)

        return {
            "combustibil": combustibil.denumire,
            "pret_final": round(pret_final, 2),
            "timestamp": datetime.now()
        }