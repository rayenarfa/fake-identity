"""
Finance generator - generates fake credit card information (Luhn-valid)
"""

from datetime import datetime, timedelta
from utils.luhn import generate_luhn_card_number

CARD_TYPES = [
    {"name": "Visa", "prefix": "4"},
    {"name": "Mastercard", "prefix": "5"},
    {"name": "American Express", "prefix": "37"},
    {"name": "Discover", "prefix": "6"},
]


def generate_finance(prng):
    """Generate finance information"""
    card_type = prng.pick(CARD_TYPES)
    
    # Generate Luhn-valid card number
    length = 15 if card_type["prefix"] == "37" else 16  # AmEx is 15 digits
    card_number = generate_luhn_card_number(card_type["prefix"], length, prng)
    
    # Format card number with spaces
    formatted = ' '.join([card_number[i:i+4] for i in range(0, len(card_number), 4)])
    
    # Generate expiration (1-60 months from now)
    now = datetime.now()
    months_from_now = prng.int_inclusive(1, 60)
    expiration_date = now + timedelta(days=months_from_now * 30)
    
    expiration_month = expiration_date.month
    expiration_year = expiration_date.year
    
    # Generate CVC (3-4 digits)
    cvc_length = 4 if card_type["prefix"] == "37" else 3  # AmEx has 4-digit CVC
    cvc = str(prng.int(10 ** (cvc_length - 1), 10 ** cvc_length - 1)).zfill(cvc_length)
    
    return {
        "card_type": card_type["name"],
        "card_number": formatted,
        "expiration_month": expiration_month,
        "expiration_year": expiration_year,
        "cvc": cvc,
    }



