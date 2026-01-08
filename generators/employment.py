"""
Employment generator - generates occupation, company, and skills
"""

from data.employment import get_occupations, get_companies, get_skills_by_occupation, get_default_skills


def generate_employment(prng):
    """Generate employment information"""
    occupations = get_occupations()
    companies = get_companies()
    skills_map = get_skills_by_occupation()
    default_skills = get_default_skills()
    
    occupation = prng.pick(occupations)
    company = prng.pick(companies)
    
    # Get skills based on occupation, or use default skills
    occupation_skills = skills_map.get(occupation, default_skills)
    
    # Select 3-6 skills
    skill_count = prng.int_inclusive(3, 6)
    skills = prng.pick_many(occupation_skills, skill_count)
    
    return {
        "company": company,
        "occupation": occupation,
        "skills": skills,
    }



