"""
Name datasets organized by country and gender
"""


class NameSet:
    def __init__(self, male, female, unisex):
        self.male = male
        self.female = female
        self.unisex = unisex


def get_first_name_sets():
    return {
        "US": NameSet(
            male=[
                "James", "John", "Robert", "Michael", "William", "David", "Richard", "Joseph",
                "Thomas", "Christopher", "Charles", "Daniel", "Matthew", "Anthony", "Mark",
                "Donald", "Steven", "Paul", "Andrew", "Joshua", "Kenneth", "Kevin", "Brian",
                "George", "Timothy", "Ronald", "Jason", "Edward", "Jeffrey", "Ryan", "Jacob",
                "Gary", "Nicholas", "Eric", "Jonathan", "Stephen", "Larry", "Justin", "Scott",
                "Brandon", "Benjamin", "Samuel", "Frank", "Gregory", "Raymond", "Alexander",
                "Patrick", "Jack", "Dennis", "Jerry", "Tyler", "Aaron", "Jose", "Henry",
                "Adam", "Douglas", "Nathan", "Zachary", "Kyle", "Noah", "Ethan", "Jeremy"
            ],
            female=[
                "Mary", "Patricia", "Jennifer", "Linda", "Elizabeth", "Barbara", "Susan",
                "Jessica", "Sarah", "Karen", "Nancy", "Lisa", "Betty", "Margaret", "Sandra",
                "Ashley", "Kimberly", "Emily", "Donna", "Michelle", "Dorothy", "Carol",
                "Amanda", "Melissa", "Deborah", "Stephanie", "Rebecca", "Sharon", "Laura",
                "Cynthia", "Kathleen", "Amy", "Shirley", "Angela", "Helen", "Anna", "Brenda",
                "Pamela", "Nicole", "Emma", "Samantha", "Katherine", "Christine", "Debra",
                "Rachel", "Carolyn", "Janet", "Virginia", "Maria", "Heather", "Diane",
                "Julie", "Joyce", "Victoria", "Kelly", "Christina", "Joan", "Evelyn"
            ],
            unisex=["Alex", "Jordan", "Taylor", "Casey", "Morgan", "Riley", "Avery", "Quinn", "Cameron", "Dakota"]
        ),
        "GB": NameSet(
            male=[
                "Oliver", "Jack", "Harry", "George", "Noah", "Charlie", "Muhammad", "Thomas",
                "Oscar", "William", "Leo", "Arthur", "James", "Henry", "Freddie", "Archie",
                "Theo", "Joshua", "Alexander", "Logan", "Isaac", "Edward", "Lucas", "Ethan",
                "Mason", "Sebastian", "Harrison", "Joseph", "Max", "Samuel", "Daniel", "Reuben",
                "Adam", "Rory", "Toby", "Jake", "Louie", "Finley", "Theodore", "Benjamin"
            ],
            female=[
                "Olivia", "Amelia", "Isla", "Ava", "Mia", "Sophia", "Grace", "Freya",
                "Lily", "Emily", "Ella", "Poppy", "Isabella", "Sophie", "Charlotte", "Matilda",
                "Harper", "Evelyn", "Florence", "Willow", "Sienna", "Ivy", "Rosie", "Elsie",
                "Luna", "Chloe", "Phoebe", "Daisy", "Millie", "Aria", "Penelope", "Violet",
                "Layla", "Maya", "Esme", "Alice", "Bonnie", "Thea", "Nora", "Harriet"
            ],
            unisex=["Alex", "Jordan", "Taylor", "Casey", "Morgan", "Riley", "Avery", "Quinn", "Cameron"]
        ),
        "CA": NameSet(
            male=[
                "Liam", "Noah", "Oliver", "Lucas", "Benjamin", "Mason", "Ethan", "Alexander",
                "Henry", "James", "Michael", "Daniel", "Logan", "Jackson", "Levi", "Sebastian",
                "Mateo", "Jack", "Aiden", "Owen", "Samuel", "Joseph", "John", "David",
                "Wyatt", "Matthew", "Luke", "Asher", "Carter", "Julian", "Grayson", "Leo",
                "Jayden", "Theodore", "Gabriel", "Anthony", "Dylan", "Lincoln", "Jaxon"
            ],
            female=[
                "Olivia", "Emma", "Charlotte", "Amelia", "Sophia", "Isabella", "Ava", "Mia",
                "Evelyn", "Luna", "Harper", "Camila", "Sofia", "Aria", "Scarlett", "Victoria",
                "Madison", "Lily", "Grace", "Chloe", "Penelope", "Layla", "Riley", "Zoey",
                "Nora", "Eleanor", "Hannah", "Lillian", "Addison", "Aubrey", "Ellie",
                "Stella", "Natalie", "Zoe", "Leah", "Hazel", "Violet", "Aurora", "Savannah"
            ],
            unisex=["Alex", "Jordan", "Taylor", "Casey", "Morgan", "Riley", "Avery", "Quinn", "Cameron"]
        ),
        "AU": NameSet(
            male=[
                "Oliver", "Noah", "Jack", "William", "Leo", "Lucas", "Henry", "Thomas",
                "Charlie", "Alexander", "Mason", "Max", "Ethan", "Archie", "Theo", "Luca",
                "Harrison", "Oscar", "Isaac", "Sebastian", "James", "Hunter", "Logan", "Lachlan",
                "Muhammad", "Benjamin", "Jackson", "Liam", "Cooper", "Samuel", "Daniel", "Riley",
                "Jaxon", "Hugo", "Aiden", "Finn", "Zachary", "Jake", "Elijah", "Matthew"
            ],
            female=[
                "Olivia", "Charlotte", "Amelia", "Isla", "Mia", "Ava", "Grace", "Willow",
                "Sophia", "Chloe", "Lily", "Ella", "Matilda", "Harper", "Zoe", "Emily",
                "Sienna", "Isabella", "Poppy", "Evelyn", "Freya", "Aria", "Ivy", "Luna",
                "Ruby", "Scarlett", "Penelope", "Violet", "Florence", "Alice", "Layla", "Maya",
                "Rosie", "Elsie", "Sofia", "Phoebe", "Bonnie", "Thea", "Nora", "Hannah"
            ],
            unisex=["Alex", "Jordan", "Taylor", "Casey", "Morgan", "Riley", "Avery", "Quinn", "Cameron"]
        ),
        "DE": NameSet(
            male=[
                "Ben", "Paul", "Leon", "Finn", "Noah", "Emil", "Henry", "Luis", "Maximilian",
                "Theo", "Felix", "Anton", "Matteo", "Liam", "Elias", "Max", "Milan", "Oskar",
                "Luca", "Jonas", "Jakob", "Julian", "Mats", "Samuel", "Lio", "Carl", "Moritz",
                "Leo", "Alexander", "David", "Philipp", "Jannis", "Marlon", "Emilian", "Lian",
                "Niklas", "Aaron", "Jona", "Lennard", "Linus"
            ],
            female=[
                "Emma", "Hannah", "Mia", "Sophia", "Emilia", "Lina", "Ella", "Leni", "Mila",
                "Clara", "Frieda", "Mathilda", "Ida", "Luise", "Marie", "Anna", "Lea", "Amelie",
                "Lia", "Greta", "Charlotte", "Lilly", "Nora", "Elena", "Marlene", "Elisa",
                "Johanna", "Paula", "Rosa", "Thea", "Amalia", "Helena", "Isabella", "Julia",
                "Lara", "Maya", "Olivia", "Sofia", "Victoria", "Zoe"
            ],
            unisex=["Alex", "Kim", "Robin", "Sam", "Jamie"]
        ),
        "FR": NameSet(
            male=[
                "Gabriel", "Raphaël", "Léo", "Louis", "Lucas", "Adam", "Arthur", "Hugo",
                "Jules", "Maël", "Paul", "Eden", "Nathan", "Aaron", "Gabin", "Noah", "Naël",
                "Liam", "Ethan", "Mohamed", "Léon", "Marius", "Victor", "Tom", "Sacha", "Isaac",
                "Malo", "Théo", "Nolan", "Antoine", "Maxime", "Alexandre", "Timéo",
                "Eliott", "Mathis", "Axel", "Noé", "Enzo", "Luka"
            ],
            female=[
                "Jade", "Louise", "Ambre", "Alba", "Emma", "Rose", "Alice", "Lina", "Mia",
                "Anna", "Léna", "Chloé", "Luna", "Inès", "Julia", "Léa", "Manon", "Iris",
                "Giulia", "Lila", "Victoria", "Agathe", "Romy", "Mila", "Éléna", "Zoé", "Lya",
                "Charlie", "Élise", "Louna", "Margaux", "Lucie", "Eva", "Olivia", "Sofia",
                "Léonie", "Mya", "Nina", "Camille", "Sarah"
            ],
            unisex=["Alex", "Camille", "Dominique", "Noé", "Sacha"]
        ),
        "JP": NameSet(
            male=[
                "Hiroshi", "Takeshi", "Kenji", "Yuki", "Satoshi", "Taro", "Jiro", "Akira",
                "Daiki", "Kaito", "Ren", "Haruto", "Yuto", "Sota", "Riku", "Sora",
                "Hayato", "Ryota", "Kenta", "Shota", "Ryo", "Kazuki", "Shun", "Yuma", "Kota",
                "Tsubasa", "Minato", "Soma", "Haruki", "Rui", "Koki", "Sosuke"
            ],
            female=[
                "Yuki", "Sakura", "Aoi", "Hana", "Mei", "Yui", "Rin", "Akari", "Koharu",
                "Mio", "Sora", "Hinata", "Yuna", "Riko", "Mika", "Nana", "Kana", "Mai",
                "Ema", "Rina", "Momo", "Kokoro", "Himari", "Ichika", "Akane", "Yuzuki",
                "Suzu", "Noa", "Kotone", "Miyu", "Rika", "Nanami", "Haruka", "Ayaka",
                "Misaki", "Yuka", "Airi", "Risa", "Miyuki", "Sayaka"
            ],
            unisex=["Ren", "Akira", "Haru", "Sora", "Kai"]
        ),
    }


def get_last_name_sets():
    return {
        "US": [
            "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
            "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", "Anderson", "Thomas",
            "Taylor", "Moore", "Jackson", "Martin", "Lee", "Thompson", "White", "Harris",
            "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young", "Allen",
            "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores", "Green",
            "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter",
            "Roberts", "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker", "Cruz"
        ],
        "GB": [
            "Smith", "Jones", "Taylor", "Williams", "Brown", "Davies", "Evans", "Wilson",
            "Thomas", "Roberts", "Johnson", "Lewis", "Walker", "Robinson", "Wood", "Thompson",
            "White", "Watson", "Jackson", "Wright", "Green", "Harris", "Cooper", "King",
            "Lee", "Martin", "Clarke", "James", "Morgan", "Hughes", "Edwards", "Hill",
            "Moore", "Clark", "Harrison", "Scott", "Young", "Morris", "Hall", "Ward",
            "Turner", "Carter", "Phillips", "Mitchell", "Patel", "Adams", "Campbell", "Anderson"
        ],
        "CA": [
            "Smith", "Brown", "Tremblay", "Martin", "Roy", "Gagnon", "Lee", "Wilson",
            "Johnson", "MacDonald", "Taylor", "Campbell", "Anderson", "Jones", "Leblanc",
            "White", "Harris", "Thompson", "Robinson", "Clark", "Lewis", "Walker", "Young",
            "King", "Wright", "Scott", "Stewart", "Morris", "Mitchell", "Ross", "Patel",
            "Moore", "Jackson", "Evans", "Thomas", "Roberts", "Green", "Baker", "Adams"
        ],
        "AU": [
            "Smith", "Jones", "Williams", "Brown", "Wilson", "Taylor", "Johnson", "White",
            "Martin", "Anderson", "Thompson", "Nguyen", "Thomas", "Walker", "Harris", "Lee",
            "Ryan", "Robinson", "Kelly", "King", "Davis", "Wright", "Evans", "Wood",
            "Jackson", "Green", "Clark", "Lewis", "Roberts", "Turner",
            "Hill", "Scott", "Cooper", "Morris", "Ward", "James", "Watson", "Mitchell"
        ],
        "DE": [
            "Müller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker",
            "Schulz", "Hoffmann", "Schäfer", "Koch", "Bauer", "Richter", "Klein", "Wolf",
            "Schröder", "Neumann", "Schwarz", "Zimmermann", "Braun", "Krüger", "Hofmann",
            "Hartmann", "Lange", "Schmitt", "Werner", "Schmitz", "Krause", "Meier", "Lehmann",
            "Schmid", "Schulze", "Maier", "Köhler", "Herrmann", "König", "Walter", "Huber",
            "Mayer", "Peters", "Fuchs", "Sauer", "Lang", "Scholz", "Möller", "Weiß"
        ],
        "FR": [
            "Martin", "Bernard", "Thomas", "Petit", "Robert", "Richard", "Durand", "Dubois",
            "Moreau", "Laurent", "Simon", "Michel", "Lefebvre", "Leroy", "Roux", "David",
            "Bertrand", "Morel", "Fournier", "Girard", "Bonnet", "Dupont", "Lambert", "Fontaine",
            "Rousseau", "Vincent", "Muller", "Lefevre", "Faure", "Andre", "Mercier", "Blanc",
            "Guerin", "Boyer", "Garnier", "Chevalier", "Francois", "Legrand", "Gauthier", "Garcia",
            "Perrin", "Robin", "Clement", "Morin", "Nicolas", "Henry", "Roussel", "Mathieu"
        ],
        "JP": [
            "Sato", "Suzuki", "Takahashi", "Tanaka", "Watanabe", "Ito", "Yamamoto", "Nakamura",
            "Kobayashi", "Kato", "Yoshida", "Yamada", "Sasaki", "Yamaguchi", "Saito", "Matsumoto",
            "Inoue", "Kimura", "Hayashi", "Shimizu", "Yamazaki", "Mori", "Abe", "Ikeda",
            "Hashimoto", "Yamashita", "Ishikawa", "Nakajima", "Maeda", "Fujita", "Ogawa", "Goto",
            "Okada", "Hasegawa", "Murakami", "Kondo", "Ishii", "Sakamoto", "Endo",
            "Aoki", "Fujii", "Nishimura", "Fukuda", "Ota", "Miura", "Fujiwara", "Okamoto"
        ],
    }



