"""
Generate a UUID v4 (random UUID)
Uses a seeded PRNG for deterministic generation
"""

HEX_DIGITS = '0123456789abcdef'


def generate_uuid(prng):
    """Generate a UUID v4"""
    uuid = ''
    
    for i in range(32):
        if i == 12:
            uuid += '4'  # Version 4
        elif i == 16:
            # Variant bits: 10xx
            variant_digits = ['8', '9', 'a', 'b']
            uuid += prng.pick(variant_digits)
        else:
            uuid += prng.pick(HEX_DIGITS)
        
        # Add hyphens at appropriate positions
        if i in [7, 11, 15, 19]:
            uuid += '-'
    
    return uuid



