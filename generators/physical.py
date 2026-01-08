"""
Physical attributes generator - generates height, weight, and blood type
"""

from data.physical import get_blood_type_distribution


def generate_physical(prng, gender):
    """Generate physical attributes"""
    # Height generation (in cm, then convert)
    if gender == "male":
        height_cm = prng.float(160, 200)
    elif gender == "female":
        height_cm = prng.float(150, 185)
    else:  # non-binary
        height_cm = prng.float(155, 192)
    
    # Convert to feet and inches
    total_inches = round(height_cm / 2.54)
    height_feet = total_inches // 12
    height_inches = total_inches % 12
    
    # Weight generation (correlated with height)
    # BMI range roughly 18.5-30 (healthy to slightly overweight)
    bmi = prng.float(18.5, 30)
    weight_kg = round((bmi * (height_cm / 100) ** 2) * 10) / 10
    weight_lb = round(weight_kg * 2.20462)
    
    # Blood type (weighted by real-world distribution)
    blood_types = get_blood_type_distribution()
    types = [bt["type"] for bt in blood_types]
    weights = [bt["weight"] for bt in blood_types]
    blood_type = prng.weighted_pick(types, weights)
    
    return {
        "height_feet": height_feet,
        "height_inches": height_inches,
        "height_cm": round(height_cm),
        "weight_lb": weight_lb,
        "weight_kg": weight_kg,
        "blood_type": blood_type,
    }



