"""
Country data with phone codes, address formats, and currencies
"""


class Country:
    def __init__(self, code, name, phone_code, address_format, currency):
        self.code = code
        self.name = name
        self.phone_code = phone_code
        self.address_format = address_format
        self.currency = currency


def get_countries():
    return [
        Country("US", "United States", "+1", "us", "USD"),
        Country("GB", "United Kingdom", "+44", "uk", "GBP"),
        Country("CA", "Canada", "+1", "us", "CAD"),
        Country("AU", "Australia", "+61", "us", "AUD"),
        Country("DE", "Germany", "+49", "europe", "EUR"),
        Country("FR", "France", "+33", "europe", "EUR"),
        Country("IT", "Italy", "+39", "europe", "EUR"),
        Country("ES", "Spain", "+34", "europe", "EUR"),
        Country("NL", "Netherlands", "+31", "europe", "EUR"),
        Country("BE", "Belgium", "+32", "europe", "EUR"),
        Country("CH", "Switzerland", "+41", "europe", "CHF"),
        Country("AT", "Austria", "+43", "europe", "EUR"),
        Country("SE", "Sweden", "+46", "europe", "SEK"),
        Country("NO", "Norway", "+47", "europe", "NOK"),
        Country("DK", "Denmark", "+45", "europe", "DKK"),
        Country("FI", "Finland", "+358", "europe", "EUR"),
        Country("PL", "Poland", "+48", "europe", "PLN"),
        Country("JP", "Japan", "+81", "asia", "JPY"),
        Country("CN", "China", "+86", "asia", "CNY"),
        Country("KR", "South Korea", "+82", "asia", "KRW"),
        Country("IN", "India", "+91", "asia", "INR"),
        Country("BR", "Brazil", "+55", "us", "BRL"),
        Country("MX", "Mexico", "+52", "us", "MXN"),
        Country("AR", "Argentina", "+54", "us", "ARS"),
        Country("ZA", "South Africa", "+27", "us", "ZAR"),
        Country("NZ", "New Zealand", "+64", "us", "NZD"),
        Country("IE", "Ireland", "+353", "europe", "EUR"),
        Country("PT", "Portugal", "+351", "europe", "EUR"),
        Country("GR", "Greece", "+30", "europe", "EUR"),
    ]



