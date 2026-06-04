"""Bundled sample dataset of NSW suburbs with postcodes and coordinates.

This is a representative subset for demonstration. The lookup logic works
identically against the full Australia Post / data.NSW locality dataset.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Suburb:
    name: str
    postcode: str
    latitude: float
    longitude: float


SUBURBS: list[Suburb] = [
    Suburb("Sydney", "2000", -33.8688, 151.2093),
    Suburb("Parramatta", "2150", -33.8150, 151.0011),
    Suburb("Newcastle", "2300", -32.9283, 151.7817),
    Suburb("Wollongong", "2500", -34.4248, 150.8931),
    Suburb("Penrith", "2750", -33.7510, 150.6940),
    Suburb("Liverpool", "2170", -33.9203, 150.9237),
    Suburb("Bondi Beach", "2026", -33.8908, 151.2743),
    Suburb("Manly", "2095", -33.7969, 151.2840),
    Suburb("Chatswood", "2067", -33.7969, 151.1803),
    Suburb("Blacktown", "2148", -33.7711, 150.9057),
    Suburb("Campbelltown", "2560", -34.0650, 150.8142),
    Suburb("Hornsby", "2077", -33.7048, 151.0993),
    Suburb("Bankstown", "2200", -33.9171, 151.0349),
    Suburb("Ryde", "2112", -33.8126, 151.1036),
    Suburb("Sutherland", "2232", -34.0316, 151.0570),
    Suburb("Coffs Harbour", "2450", -30.2963, 153.1157),
    Suburb("Wagga Wagga", "2650", -35.1082, 147.3598),
    Suburb("Dubbo", "2830", -32.2569, 148.6011),
    Suburb("Albury", "2640", -36.0737, 146.9135),
    Suburb("Tamworth", "2340", -31.0905, 150.9290),
]
