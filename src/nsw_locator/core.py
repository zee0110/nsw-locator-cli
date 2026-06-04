"""Core lookup and geo logic — pure functions, fully unit-testable."""
from math import asin, cos, radians, sin, sqrt

from nsw_locator.data import SUBURBS, Suburb

EARTH_RADIUS_KM = 6371.0


def find_by_name(query: str) -> list[Suburb]:
    """Case-insensitive substring match on suburb name."""
    q = query.strip().lower()
    if not q:
        return []
    return [s for s in SUBURBS if q in s.name.lower()]


def find_by_postcode(postcode: str) -> list[Suburb]:
    """Exact postcode match."""
    pc = postcode.strip()
    return [s for s in SUBURBS if s.postcode == pc]


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Great-circle distance between two points in kilometres."""
    lat1, lon1, lat2, lon2 = map(radians, (lat1, lon1, lat2, lon2))
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * asin(sqrt(a))


def distance_between(name_a: str, name_b: str) -> float:
    """Distance in km between two suburbs identified by (unique) name match."""
    matches_a = find_by_name(name_a)
    matches_b = find_by_name(name_b)
    if not matches_a:
        raise ValueError(f"No suburb matching '{name_a}'.")
    if not matches_b:
        raise ValueError(f"No suburb matching '{name_b}'.")
    a, b = matches_a[0], matches_b[0]
    return haversine_km(a.latitude, a.longitude, b.latitude, b.longitude)


def nearest(name: str, n: int = 3) -> list[tuple[Suburb, float]]:
    """The n nearest other suburbs to the named suburb, with distances."""
    matches = find_by_name(name)
    if not matches:
        raise ValueError(f"No suburb matching '{name}'.")
    origin = matches[0]
    distances = [
        (s, haversine_km(origin.latitude, origin.longitude, s.latitude, s.longitude))
        for s in SUBURBS
        if s.name != origin.name
    ]
    distances.sort(key=lambda pair: pair[1])
    return distances[:n]
