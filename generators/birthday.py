"""
Birthday generator - generates realistic birthdays with age consistency
"""

from datetime import datetime, date


def generate_birthday(prng, min_age=18, max_age=80):
    """Generate a birthday with age consistency"""
    current_year = datetime.now().year
    age = prng.int_inclusive(min_age, max_age)
    birth_year = current_year - age
    
    # Generate month (1-12)
    month = prng.int_inclusive(1, 12)
    
    # Generate day based on month (handling leap years)
    if month == 2:
        # February - check for leap year
        is_leap_year = (birth_year % 4 == 0 and birth_year % 100 != 0) or (birth_year % 400 == 0)
        max_day = 29 if is_leap_year else 28
    elif month in [4, 6, 9, 11]:
        max_day = 30  # April, June, September, November
    else:
        max_day = 31  # All other months
    
    day = prng.int_inclusive(1, max_day)
    
    # Create date
    birth_date = date(birth_year, month, day)
    date_str = birth_date.isoformat()
    
    return {
        "date": date_str,
        "age": age,
        "day": day,
        "month": month,
        "year": birth_year,
    }



