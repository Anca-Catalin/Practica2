from dataclasses import dataclass


@dataclass
class DatePiata:

    pret_competitor_benzina_standard: float
    pret_competitor_benzina_premium: float

    pret_competitor_motorina_standard: float
    pret_competitor_motorina_premium: float

    procent_stoc_statie: float

    indice_trafic: float
    indice_cerere: float

    factor_vreme: float





@dataclass
class CombustibilPetrom:
    denumire: str
    pret_baza: float
    marja_minima: float
    marja_maxima: float



