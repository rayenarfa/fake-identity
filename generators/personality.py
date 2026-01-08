"""
Personality generator - generates MBTI types
"""

MBTI_TYPES = [
    "INTJ", "INTP", "ENTJ", "ENTP",
    "INFJ", "INFP", "ENFJ", "ENFP",
    "ISTJ", "ISFJ", "ESTJ", "ESFJ",
    "ISTP", "ISFP", "ESTP", "ESFP",
]


def generate_mbti(prng):
    """Generate MBTI type"""
    return prng.pick(MBTI_TYPES)



