"""
Central identity assembler - composes all generators into a complete identity
"""

import time
import json
from utils.prng import SeededPRNG
from utils.uuid import generate_uuid
from data.countries import get_countries
from data.vehicles import get_vehicles
from data.interests import (
    get_hobbies, get_movies, get_tv_shows, get_games,
    get_platforms, get_animals, get_weather_types, get_colors
)
from generators.name import generate_name
from generators.address import generate_address
from generators.phone import generate_phone
from generators.birthday import generate_birthday
from generators.zodiac import get_zodiac_sign
from generators.personality import generate_mbti
from generators.physical import generate_physical
from generators.employment import generate_employment
from generators.finance import generate_finance
from generators.online import generate_online_identity


def generate_identity(seed=None):
    """Generate a complete fake identity"""
    if seed is None:
        seed = int(time.time() * 1000)
    
    prng = SeededPRNG(seed)
    
    # Select country
    countries = get_countries()
    country = prng.pick(countries)
    
    # Select gender
    genders = ["male", "female", "non-binary"]
    gender = prng.pick(genders)
    
    # Generate name
    name = generate_name(prng, country.code, gender)
    
    # Generate address
    address = generate_address(prng, country.code, countries)
    
    # Generate phone
    phone = generate_phone(prng, country.code, countries)
    
    # Generate birthday
    birthday = generate_birthday(prng)
    
    # Generate zodiac from birthday
    zodiac = get_zodiac_sign(birthday["month"], birthday["day"])
    
    # Generate MBTI
    mbti = generate_mbti(prng)
    
    # Generate physical attributes
    physical = generate_physical(prng, gender)
    
    # Generate employment
    employment = generate_employment(prng)
    
    # Generate finance
    finance = generate_finance(prng)
    
    # Generate online identity
    online = generate_online_identity(prng, name["first"], name["last"])
    
    # Generate interests
    hobbies_list = get_hobbies()
    movies_list = get_movies()
    tv_shows_list = get_tv_shows()
    games_list = get_games()
    platforms_list = get_platforms()
    animals_list = get_animals()
    weather_types_list = get_weather_types()
    colors_list = get_colors()
    
    interests = {
        "hobbies": prng.pick_many(hobbies_list, prng.int_inclusive(3, 6)),
        "favorite_movies": prng.pick_many(movies_list, prng.int_inclusive(2, 4)),
        "favorite_tv_shows": prng.pick_many(tv_shows_list, prng.int_inclusive(2, 4)),
        "favorite_games": prng.pick_many(games_list, prng.int_inclusive(2, 4)),
        "favorite_platform": prng.pick(platforms_list),
        "favorite_animal": prng.pick(animals_list),
        "favorite_weather": prng.pick(weather_types_list),
        "favorite_color": prng.pick(colors_list),
    }
    
    # Generate vehicle
    vehicles = get_vehicles()
    vehicle = prng.pick(vehicles)
    
    # Generate GUID
    guid = generate_uuid(prng)
    
    return {
        "seed": seed,
        "gender": gender,
        "name": name,
        "address": address,
        "phone": phone,
        "birthday": birthday,
        "zodiac": zodiac,
        "mbti": mbti,
        "physical": physical,
        "employment": employment,
        "finance": finance,
        "online": online,
        "interests": interests,
        "vehicle": vehicle,
        "guid": guid,
    }


def export_identity(identity):
    """Export identity to formatted text"""
    gender_str = identity["gender"].title()
    
    middle_name_line = f"Middle Name: {identity['name']['middle']}\n" if identity['name'].get('middle') else ""
    state_line = f"State/Province: {identity['address']['state']}\n" if identity['address'].get('state') else ""
    
    return f"""FAKE IDENTITY GENERATOR
===========================================
⚠️ WARNING: All data below is FAKE and intended for privacy, testing, or fictional use only.
===========================================

IDENTITY CORE
-------------
Gender: {gender_str}
Full Name: {identity['name']['full']}
First Name: {identity['name']['first']}
{middle_name_line}Last Name: {identity['name']['last']}

ADDRESS
-------
Street: {identity['address']['street']}
City: {identity['address']['city']}
{state_line}Postal Code: {identity['address']['postal_code']}
Country: {identity['address']['country']}
Coordinates: {identity['address']['coordinates']['lat']:.6f}, {identity['address']['coordinates']['lng']:.6f}

CONTACT INFORMATION
------------------
Phone: {identity['phone']['country_code']} {identity['phone']['formatted']}
Birthday: {identity['birthday']['date']}
Age: {identity['birthday']['age']}
Zodiac Sign: {identity['zodiac']}
MBTI: {identity['mbti']}

PHYSICAL ATTRIBUTES
-------------------
Height: {identity['physical']['height_feet']}'{identity['physical']['height_inches']}" ({identity['physical']['height_cm']} cm)
Weight: {identity['physical']['weight_lb']} lb ({identity['physical']['weight_kg']:.1f} kg)
Blood Type: {identity['physical']['blood_type']}

EMPLOYMENT
----------
Company: {identity['employment']['company']}
Occupation: {identity['employment']['occupation']}
Skills: {', '.join(identity['employment']['skills'])}

FINANCE (FAKE - FOR TESTING ONLY)
----------------------------------
⚠️ WARNING: All financial data is FAKE
Card Type: {identity['finance']['card_type']}
Card Number: {identity['finance']['card_number']}
Expiration: {identity['finance']['expiration_month']:02d}/{identity['finance']['expiration_year']}
CVC: {identity['finance']['cvc']}

ONLINE IDENTITY
---------------
Username: {identity['online']['username']}
Email: {identity['online']['email']}
Password: {identity['online']['password']}
Website: {identity['online']['website']}
User Agent: {identity['online']['user_agent']}

INTERESTS
---------
Hobbies: {', '.join(identity['interests']['hobbies'])}
Favorite Movies: {', '.join(identity['interests']['favorite_movies'])}
Favorite TV Shows: {', '.join(identity['interests']['favorite_tv_shows'])}
Favorite Games: {', '.join(identity['interests']['favorite_games'])}
Favorite Platform: {identity['interests']['favorite_platform']}
Favorite Animal: {identity['interests']['favorite_animal']}
Favorite Weather: {identity['interests']['favorite_weather']}
Favorite Color: {identity['interests']['favorite_color']}

MISCELLANEOUS
-------------
Vehicle: {identity['vehicle']}
GUID/UUID: {identity['guid']}
Seed: {identity['seed']}

===========================================
Generated by Fake Identity Generator
Seed: {identity['seed']}
===========================================
"""



