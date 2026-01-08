"""
Luhn algorithm implementation for generating valid fake credit card numbers
"""


def luhn_checksum(card_number):
    """Calculate Luhn checksum digit"""
    sum_val = 0
    is_even = False
    
    for digit in reversed(card_number):
        if digit.isdigit():
            d = int(digit)
            if is_even:
                d *= 2
                if d > 9:
                    d -= 9
            sum_val += d
            is_even = not is_even
    
    return (10 - (sum_val % 10)) % 10


def generate_luhn_card_number(prefix, length, prng):
    """Generate a Luhn-valid credit card number"""
    card_number = prefix
    remaining_length = length - len(prefix) - 1  # -1 for checksum digit
    
    for _ in range(remaining_length):
        card_number += str(prng.int(0, 10))
    
    # Add checksum digit
    checksum = luhn_checksum(card_number)
    card_number += str(checksum)
    
    return card_number


def validate_luhn(card_number):
    """Validate a credit card number using Luhn algorithm"""
    checksum = luhn_checksum(card_number[:-1])
    return checksum == int(card_number[-1])



