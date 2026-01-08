"""
Name generator - generates first and last names based on country and gender
"""

from data.names import get_first_name_sets, get_last_name_sets


def generate_name(prng, country_code, gender):
    """Generate a name based on country and gender"""
    first_name_sets = get_first_name_sets()
    last_name_sets = get_last_name_sets()
    
    # Fallback to US if country not found
    country = country_code if country_code in first_name_sets else "US"
    
    name_set = first_name_sets.get(country, first_name_sets["US"])
    last_names = last_name_sets.get(country, last_name_sets.get("US", last_name_sets.get("DEFAULT", [])))
    
    # 10% chance of unisex name, otherwise gender-specific
    if prng.random() < 0.1 and name_set.unisex:
        first = prng.pick(name_set.unisex)
    else:
        if gender == "male":
            first = prng.pick(name_set.male)
        elif gender == "female":
            first = prng.pick(name_set.female)
        else:  # non-binary
            if prng.random() < 0.5 and name_set.unisex:
                first = prng.pick(name_set.unisex)
            else:
                all_names = name_set.male + name_set.female
                first = prng.pick(all_names)
    
    # 30% chance of middle name
    middle = None
    if prng.random() < 0.3:
        if gender == "male":
            middle = prng.pick(name_set.male)
        elif gender == "female":
            middle = prng.pick(name_set.female)
        else:
            all_names = name_set.male + name_set.female + name_set.unisex
            middle = prng.pick(all_names)
    
    last = prng.pick(last_names)
    
    full = f"{first} {middle} {last}" if middle else f"{first} {last}"
    
    return {
        "first": first,
        "middle": middle,
        "last": last,
        "full": full
    }



