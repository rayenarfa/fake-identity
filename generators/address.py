"""
Address generator - generates addresses based on country format
"""

from data.addresses import get_street_names, get_cities, get_states, generate_postal_code

# Approximate country bounds for coordinate generation
COUNTRY_BOUNDS = {
    "US": {"lat": (24.5, 49.4), "lng": (-125.0, -66.9)},
    "GB": {"lat": (49.9, 60.8), "lng": (-8.6, 1.8)},
    "CA": {"lat": (41.7, 83.1), "lng": (-141.0, -52.6)},
    "AU": {"lat": (-43.6, -10.7), "lng": (113.3, 153.6)},
    "DE": {"lat": (47.3, 55.1), "lng": (5.9, 15.0)},
    "FR": {"lat": (41.3, 51.1), "lng": (-5.1, 9.6)},
    "JP": {"lat": (24.2, 45.5), "lng": (123.0, 145.8)},
}


def generate_address(prng, country_code, countries):
    """Generate an address based on country"""
    country = next((c for c in countries if c.code == country_code), countries[0])
    fallback_code = country.code
    
    street_names = get_street_names()
    cities = get_cities()
    states = get_states()
    
    # Get street name
    street_set = street_names.get(fallback_code, street_names.get("US", []))
    street_name = prng.pick(street_set)
    street_number = prng.int_inclusive(1, 9999)
    street = f"{street_number} {street_name}"
    
    # Get city
    city_set = cities.get(fallback_code, cities.get("US", []))
    city = prng.pick(city_set)
    
    # Get state/province if applicable
    state = None
    if fallback_code in states:
        state = prng.pick(states[fallback_code])
    
    # Generate postal code
    postal_code = generate_postal_code(fallback_code, prng)
    
    # Generate coordinates within country bounds
    bounds = COUNTRY_BOUNDS.get(fallback_code, COUNTRY_BOUNDS["US"])
    lat = prng.float(bounds["lat"][0], bounds["lat"][1])
    lng = prng.float(bounds["lng"][0], bounds["lng"][1])
    
    return {
        "street": street,
        "city": city,
        "state": state,
        "postal_code": postal_code,
        "country": country.name,
        "country_code": country.code,
        "coordinates": {"lat": lat, "lng": lng},
    }



