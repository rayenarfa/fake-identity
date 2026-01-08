"""
Phone number generator - generates phone numbers based on country format
"""


def format_phone_us_ca(prng):
    """Format phone for US/CA"""
    area = prng.int(200, 999)
    exchange = prng.int(200, 999)
    number = prng.int(1000, 9999)
    return f"({area}) {exchange}-{number}"


def format_phone_gb(prng):
    """Format phone for GB"""
    if prng.random() < 0.5:
        area = prng.int(100, 999)
        part1 = prng.int(100, 999)
        part2 = prng.int(1000, 9999)
        return f"0{area} {part1} {part2}"
    else:
        mobile = prng.int(100000, 999999)
        return f"07{mobile}"


def format_phone_au(prng):
    """Format phone for AU"""
    area = prng.int(2, 9)
    part1 = prng.int(1000, 9999)
    part2 = prng.int(1000, 9999)
    return f"0{area} {part1} {part2}"


def format_phone_de(prng):
    """Format phone for DE"""
    area = prng.int(10, 99)
    part1 = prng.int(1000, 9999)
    part2 = prng.int(1000, 9999)
    return f"0{area} {part1} {part2}"


def format_phone_fr(prng):
    """Format phone for FR"""
    mobile = prng.int(10000000, 99999999)
    mobile_str = str(mobile)
    parts = [mobile_str[i:i+2] for i in range(0, len(mobile_str), 2)]
    return f"0{' '.join(parts)}"


def format_phone_jp(prng):
    """Format phone for JP"""
    area = prng.int(10, 99)
    part1 = prng.int(1000, 9999)
    part2 = prng.int(1000, 9999)
    return f"0{area}-{part1}-{part2}"


def generate_phone(prng, country_code, countries):
    """Generate phone number based on country"""
    country = next((c for c in countries if c.code == country_code), countries[0])
    
    phone_formats = {
        "US": format_phone_us_ca,
        "CA": format_phone_us_ca,
        "GB": format_phone_gb,
        "AU": format_phone_au,
        "DE": format_phone_de,
        "FR": format_phone_fr,
        "JP": format_phone_jp,
    }
    
    format_func = phone_formats.get(country_code, format_phone_us_ca)
    formatted = format_func(prng)
    
    # Extract digits only for the number field
    number = ''.join(filter(str.isdigit, formatted))
    
    return {
        "number": number,
        "formatted": formatted,
        "country_code": country.phone_code,
    }



