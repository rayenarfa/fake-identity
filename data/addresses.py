"""
Address datasets organized by country
"""


def get_street_names():
    return {
        "US": [
            "Main Street", "Park Avenue", "Oak Street", "Elm Street", "Maple Avenue",
            "Cedar Lane", "Washington Street", "Lincoln Avenue", "Jefferson Drive",
            "Madison Street", "Adams Avenue", "Monroe Street", "Jackson Boulevard",
            "Harrison Avenue", "Tyler Street", "Polk Drive", "Taylor Avenue",
            "Fillmore Street", "Pierce Lane", "Buchanan Avenue", "Johnson Street",
            "Grant Avenue", "Hayes Drive", "Garfield Street", "Arthur Avenue",
            "Cleveland Street", "McKinley Drive", "Roosevelt Avenue", "Taft Street",
            "Wilson Avenue", "Harding Drive", "Coolidge Street", "Hoover Avenue",
            "Second Street", "Third Avenue", "Fourth Street", "Fifth Avenue",
            "First Street", "Broadway", "Church Street", "Market Street"
        ],
        "GB": [
            "High Street", "Church Road", "Mill Lane", "Park Road", "Station Road",
            "London Road", "Victoria Road", "King Street", "Queen Street", "George Street",
            "Church Street", "Market Street", "New Road", "Main Street", "School Lane",
            "Manor Road", "The Green", "Garden Street", "Bridge Road", "Hill Road",
            "Oak Avenue", "Elm Close", "Cedar Drive", "Maple Way", "Willow Lane",
            "Rose Gardens", "Lily Close", "Orchard Street", "Meadow Lane", "Field Road",
            "Wood Street", "Forest Avenue", "River Road", "Lake Drive", "Hill Street"
        ],
        "CA": [
            "Main Street", "King Street", "Queen Street", "Church Street", "Park Avenue",
            "Oak Street", "Maple Avenue", "Cedar Lane", "Elm Street", "Pine Road",
            "First Avenue", "Second Street", "Third Avenue", "Victoria Drive", "Albert Street",
            "George Street", "William Street", "Charles Avenue", "Edward Road", "James Street",
            "Bay Street", "Harbour Road", "Lake Drive", "River Road", "Forest Avenue",
            "Mountain View", "Valley Road", "Hill Street", "Sunset Boulevard", "Sunrise Avenue"
        ],
        "AU": [
            "High Street", "Main Street", "King Street", "Queen Street", "George Street",
            "William Street", "Elizabeth Street", "Victoria Street", "Albert Street", "Charles Street",
            "Park Road", "Church Street", "Station Road", "Market Street", "Bridge Road",
            "Hill Street", "Ocean Drive", "Beach Road", "River Road", "Lake Drive",
            "Forest Avenue", "Gum Tree Lane", "Wattle Street", "Jacaranda Drive", "Eucalyptus Road"
        ],
        "DE": [
            "Hauptstraße", "Bahnhofstraße", "Kirchstraße", "Dorfstraße", "Schulstraße",
            "Gartenstraße", "Parkstraße", "Waldstraße", "Bergstraße", "Talstraße",
            "Mühlenstraße", "Brückenstraße", "Marktstraße", "Neue Straße", "Alte Straße",
            "Lindenstraße", "Eichenstraße", "Buchenstraße", "Ahornstraße", "Kastanienstraße",
            "Rosenstraße", "Lilienstraße", "Tulpenstraße", "Sonnenstraße", "Mondstraße"
        ],
        "FR": [
            "Rue de la République", "Rue de la Paix", "Rue de Paris", "Avenue des Champs",
            "Rue du Commerce", "Rue de l'Église", "Rue de la Gare", "Rue Victor Hugo",
            "Avenue de la Liberté", "Rue de la Mairie", "Rue du Marché", "Place de la République",
            "Boulevard de la République", "Rue de la Poste", "Rue de l'École", "Avenue du Général",
            "Rue des Fleurs", "Rue des Roses", "Rue des Lilas", "Avenue des Tilleuls",
            "Rue de la Forêt", "Rue du Parc", "Rue de la Rivière", "Rue du Lac", "Rue de la Montagne"
        ],
        "JP": [
            "Sakura-dori", "Meiji-dori", "Ginza", "Shibuya", "Shinjuku", "Harajuku",
            "Omotesando", "Roppongi", "Akasaka", "Aoyama", "Ebisu", "Daikanyama",
            "Nakameguro", "Jingumae", "Hiroo", "Azabu", "Minato", "Chiyoda",
            "Chuo", "Setagaya", "Meguro", "Shinagawa", "Koto", "Sumida"
        ],
    }


def get_cities():
    return {
        "US": [
            "New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia",
            "San Antonio", "San Diego", "Dallas", "San Jose", "Austin", "Jacksonville",
            "Fort Worth", "Columbus", "Charlotte", "San Francisco", "Indianapolis",
            "Seattle", "Denver", "Washington", "Boston", "El Paso", "Nashville", "Detroit",
            "Oklahoma City", "Portland", "Las Vegas", "Memphis", "Louisville", "Baltimore"
        ],
        "GB": [
            "London", "Birmingham", "Manchester", "Glasgow", "Liverpool", "Leeds",
            "Edinburgh", "Bristol", "Cardiff", "Sheffield", "Newcastle", "Belfast",
            "Leicester", "Coventry", "Nottingham", "Southampton", "Derby", "Portsmouth",
            "Brighton", "Reading", "Northampton", "Luton", "Bolton", "Bournemouth", "Norwich"
        ],
        "CA": [
            "Toronto", "Montreal", "Vancouver", "Calgary", "Edmonton", "Ottawa",
            "Winnipeg", "Quebec City", "Hamilton", "Kitchener", "London", "Victoria",
            "Halifax", "Oshawa", "Windsor", "Saskatoon", "Regina", "Sherbrooke", "Kelowna"
        ],
        "AU": [
            "Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Gold Coast",
            "Newcastle", "Canberra", "Sunshine Coast", "Wollongong", "Hobart", "Geelong",
            "Townsville", "Cairns", "Toowoomba", "Darwin", "Ballarat", "Bendigo", "Albury"
        ],
        "DE": [
            "Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt", "Stuttgart",
            "Düsseldorf", "Dortmund", "Essen", "Leipzig", "Bremen", "Dresden",
            "Hannover", "Nuremberg", "Duisburg", "Bochum", "Wuppertal", "Bielefeld", "Bonn"
        ],
        "FR": [
            "Paris", "Marseille", "Lyon", "Toulouse", "Nice", "Nantes", "Strasbourg",
            "Montpellier", "Bordeaux", "Lille", "Rennes", "Reims", "Le Havre", "Saint-Étienne",
            "Toulon", "Grenoble", "Dijon", "Angers", "Nîmes", "Villeurbanne"
        ],
        "JP": [
            "Tokyo", "Yokohama", "Osaka", "Nagoya", "Sapporo", "Fukuoka", "Kobe",
            "Kawasaki", "Kyoto", "Saitama", "Hiroshima", "Sendai", "Chiba", "Kitakyushu",
            "Sakai", "Niigata", "Hamamatsu", "Shizuoka", "Sagamihara", "Okayama"
        ],
    }


def get_states():
    return {
        "US": [
            "Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut",
            "Delaware", "Florida", "Georgia", "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa",
            "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland", "Massachusetts", "Michigan",
            "Minnesota", "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire",
            "New Jersey", "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio",
            "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island", "South Carolina", "South Dakota",
            "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington", "West Virginia",
            "Wisconsin", "Wyoming"
        ],
        "CA": [
            "Alberta", "British Columbia", "Manitoba", "New Brunswick", "Newfoundland and Labrador",
            "Northwest Territories", "Nova Scotia", "Nunavut", "Ontario", "Prince Edward Island",
            "Quebec", "Saskatchewan", "Yukon"
        ],
        "AU": [
            "New South Wales", "Victoria", "Queensland", "Western Australia", "South Australia",
            "Tasmania", "Australian Capital Territory", "Northern Territory"
        ],
    }


def generate_postal_code(country_code, prng):
    """Generate postal code based on country format"""
    if country_code == "US":
        return f"{prng.int(10000, 99999):05d}"
    elif country_code == "GB":
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        return f"{prng.pick(list(letters))}{prng.pick(list(letters))}{prng.int(1, 9)}{prng.int(0, 9)} {prng.int(1, 9)}{prng.pick(list(letters))}{prng.pick(list(letters))}"
    elif country_code == "CA":
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        return f"{prng.int(1, 9)}{prng.pick(list(letters))}{prng.int(0, 9)} {prng.int(0, 9)}{prng.pick(list(letters))}{prng.int(0, 9)}"
    elif country_code == "AU":
        return f"{prng.int(1000, 9999):04d}"
    elif country_code in ["DE", "FR"]:
        return f"{prng.int(10000, 99999):05d}"
    elif country_code == "JP":
        return f"{prng.int(100, 999):03d}-{prng.int(1000, 9999):04d}"
    else:
        return f"{prng.int(10000, 99999):05d}"  # Default to US format



