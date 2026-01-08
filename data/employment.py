"""
Employment datasets: occupations, companies, and skills
"""


def get_occupations():
    return [
        "Software Engineer", "Data Scientist", "Product Manager", "UX Designer",
        "Graphic Designer", "Marketing Manager", "Sales Representative", "Accountant",
        "Financial Analyst", "Project Manager", "Business Analyst", "HR Manager",
        "Teacher", "Professor", "Nurse", "Doctor", "Pharmacist", "Dentist",
        "Lawyer", "Paralegal", "Architect", "Civil Engineer", "Mechanical Engineer",
        "Electrical Engineer", "Chef", "Restaurant Manager", "Waiter", "Bartender",
        "Retail Manager", "Cashier", "Customer Service Representative", "Writer",
        "Journalist", "Photographer", "Videographer", "Musician", "Artist",
        "Consultant", "Real Estate Agent", "Insurance Agent", "Banker", "Teller",
        "Pilot", "Flight Attendant", "Mechanic", "Electrician", "Plumber",
        "Construction Worker", "Delivery Driver", "Truck Driver", "Security Guard",
        "Police Officer", "Firefighter", "Paramedic", "Librarian", "Researcher"
    ]


def get_companies():
    return [
        "TechCorp", "Global Solutions", "Innovate Systems", "Digital Dynamics",
        "Future Enterprises", "Smart Solutions", "Prime Technologies", "Elite Services",
        "Advanced Systems", "Modern Industries", "Creative Works", "Strategic Partners",
        "Dynamic Solutions", "Progressive Group", "Visionary Corp", "Excellence Inc",
        "Summit Industries", "Apex Solutions", "Nexus Technologies", "Vertex Systems",
        "Quantum Industries", "Alpha Corporation", "Beta Solutions", "Gamma Systems",
        "Delta Enterprises", "Omega Group", "Phoenix Corp", "Titan Industries",
        "Atlas Solutions", "Mercury Systems", "Jupiter Corp", "Saturn Industries",
        "Neptune Solutions", "Pluto Systems", "Orion Corp", "Andromeda Industries"
    ]


def get_skills_by_occupation():
    return {
        "Software Engineer": [
            "JavaScript", "TypeScript", "Python", "Java", "C++", "React", "Node.js",
            "SQL", "Git", "Docker", "AWS", "Agile", "REST APIs", "GraphQL", "MongoDB"
        ],
        "Data Scientist": [
            "Python", "R", "SQL", "Machine Learning", "Statistics", "Pandas", "NumPy",
            "TensorFlow", "PyTorch", "Data Visualization", "Jupyter", "Hadoop", "Spark"
        ],
        "UX Designer": [
            "Figma", "Sketch", "Adobe XD", "User Research", "Wireframing", "Prototyping",
            "Usability Testing", "Design Systems", "Interaction Design", "Information Architecture"
        ],
        "Marketing Manager": [
            "SEO", "SEM", "Social Media Marketing", "Content Marketing", "Email Marketing",
            "Analytics", "Google Ads", "Facebook Ads", "Marketing Strategy", "Brand Management"
        ],
        "Teacher": [
            "Curriculum Development", "Lesson Planning", "Classroom Management",
            "Educational Technology", "Student Assessment", "Differentiated Instruction"
        ],
        "Nurse": [
            "Patient Care", "Medical Terminology", "CPR", "Medication Administration",
            "Electronic Health Records", "Clinical Skills", "Patient Assessment"
        ],
        "Accountant": [
            "Financial Accounting", "Tax Preparation", "QuickBooks", "Excel", "GAAP",
            "Financial Analysis", "Auditing", "Bookkeeping", "Payroll"
        ],
        "Lawyer": [
            "Legal Research", "Contract Law", "Litigation", "Legal Writing", "Client Relations",
            "Case Management", "Negotiation", "Legal Analysis", "Court Procedures"
        ],
        "Chef": [
            "Culinary Arts", "Food Safety", "Menu Planning", "Kitchen Management",
            "Food Preparation", "Cooking Techniques", "Recipe Development"
        ],
        "Writer": [
            "Creative Writing", "Copywriting", "Editing", "Proofreading", "Research",
            "Storytelling", "Content Creation", "SEO Writing", "Ghostwriting"
        ],
    }


def get_default_skills():
    return [
        "Communication", "Problem Solving", "Teamwork", "Time Management",
        "Organization", "Leadership", "Critical Thinking", "Microsoft Office",
        "Customer Service", "Project Management", "Analytical Skills", "Attention to Detail"
    ]



