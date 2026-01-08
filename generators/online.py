"""
Online identity generator - generates username, email, password, website, user agent
"""

from data.online import get_fake_domains, get_user_agents, get_email_providers


def generate_online_identity(prng, first_name, last_name):
    """Generate online identity"""
    fake_domains = get_fake_domains()
    user_agents = get_user_agents()
    email_providers = get_email_providers()
    
    first_lower = first_name.lower()
    last_lower = last_name.lower()
    first_char = first_lower[0] if first_lower else 'a'
    last_char = last_lower[0] if last_lower else 'a'
    
    # Generate username (various formats)
    username_formats = [
        lambda: f"{first_lower}{last_lower}{prng.int(10, 999)}",
        lambda: f"{first_lower}_{last_lower}",
        lambda: f"{first_lower}{prng.int(100, 999)}",
        lambda: f"{last_lower}{prng.int(100, 999)}",
        lambda: f"{first_char}{last_lower}{prng.int(10, 99)}",
        lambda: f"{first_lower}{last_char}{prng.int(100, 999)}",
    ]
    
    username = prng.pick(username_formats)()
    
    # Generate email
    email_provider = prng.pick(email_providers)
    domain = prng.pick(fake_domains)
    email_formats = [
        lambda: f"{first_lower}.{last_lower}@{email_provider}.{domain}",
        lambda: f"{first_lower}{last_lower}@{email_provider}.{domain}",
        lambda: f"{first_char}{last_lower}{prng.int(10, 99)}@{email_provider}.{domain}",
        lambda: f"{first_lower}{prng.int(100, 999)}@{email_provider}.{domain}",
    ]
    
    email = prng.pick(email_formats)()
    
    # Generate password (realistic entropy)
    password_length = prng.int_inclusive(12, 20)
    include_upper = prng.random() < 0.8
    include_numbers = prng.random() < 0.9
    include_special = prng.random() < 0.7
    
    upper_chars = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    lower_chars = list("abcdefghijklmnopqrstuvwxyz")
    number_chars = list("0123456789")
    special_chars = list("!@#$%^&*()_+-=[]{}|;:,.<>?")
    
    char_set = lower_chars.copy()
    if include_upper:
        char_set.extend(upper_chars)
    if include_numbers:
        char_set.extend(number_chars)
    if include_special:
        char_set.extend(special_chars)
    
    password_chars = []
    # Ensure at least one character from each selected category
    if include_upper:
        password_chars.append(prng.pick(upper_chars))
    if include_numbers:
        password_chars.append(prng.pick(number_chars))
    if include_special:
        password_chars.append(prng.pick(special_chars))
    
    # Fill the rest
    while len(password_chars) < password_length:
        password_chars.append(prng.pick(char_set))
    
    # Shuffle the password
    password = ''.join(prng.shuffle(password_chars))
    
    # Generate website domain
    website = f"www.{prng.pick(fake_domains)}"
    
    # Pick user agent
    user_agent = prng.pick(user_agents)
    
    return {
        "username": username,
        "email": email,
        "password": password,
        "website": website,
        "user_agent": user_agent,
    }



