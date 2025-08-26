import random

# Initial dataset
macedonian_people = [
    ("Aleksandar", "Stojanovski", "M"),
    ("Marija", "Stojanovska", "F"),
    ("Nikola", "Jovanovski", "M"),
    ("Elena", "Jovanovska", "F"),
    ("Goran", "Nikolovski", "M"),
    ("Ivana", "Nikolovska", "F"),
    ("Dejan", "Petrovski", "M"),
    ("Ana", "Petrovska", "F"),
    ("Martin", "Ivanovski", "M"),
    ("Kristina", "Ivanovska", "F"),
    ("Igor", "Stojanovski", "M"),
    ("Maja", "Stojanovska", "F"),
    ("Zoran", "Jovanovski", "M"),
    ("Biljana", "Jovanovska", "F"),
    ("Darko", "Nikolovski", "M"),
    ("Katerina", "Nikolovska", "F"),
    ("Filip", "Petrovski", "M"),
    ("Marija", "Petrovska", "F"),
    ("Stefan", "Ivanovski", "M"),
    ("Milena", "Ivanovska", "F")
]

# Extended Macedonian first names
male_names = [
    "Aleksandar", "Nikola", "Goran", "Dejan", "Martin", "Igor", "Zoran", "Darko", "Filip", "Stefan",
    "Viktor", "Damjan", "Trajce", "Slave", "Jordan", "Blagoja", "Ljupco", "Tome", "Stole", "Kire",
    "Petar", "Gjorgji", "Risto", "Vladimir", "Metodija", "Hristijan", "Marko", "Bojan", "Dime", "Aleksa",
    "Ilija", "Stojan", "Atanas", "Jovan", "Tihomir", "Mile", "Saso", "Trajan", "Kristijan", "Borjan"
]

female_names = [
    "Marija", "Elena", "Ivana", "Ana", "Kristina", "Maja", "Biljana", "Katerina", "Milena",
    "Dragana", "Sonja", "Simona", "Tamara", "Suzana", "Jovana", "Sandra", "Tatjana", "Angela",
    "Vesna", "Natasa", "Silvana", "Teodora", "Sara", "Kalina", "Anastasija", "Veronika", "Jasmina",
    "Olga", "Snezhana", "Lidija", "Aleksandra", "Nikolina", "Marijana", "Bozena", "Radmila",
    "Gordana", "Daniela", "Emilija", "Slavica", "Zorica", "Liljana"
]

# Macedonian last names (male/female variants)
last_names_male = [
    "Stojanovski", "Jovanovski", "Nikolovski", "Petrovski", "Ivanovski",
    "Trajkovski", "Georgievski", "Mitrevski", "Kostovski", "Dimitrovski",
    "Velkovski", "Todorovski", "Ristovski", "Angelovski", "Krstevski",
    "Cvetanovski", "Spasovski", "Stamenkovski", "Mitkovski", "Nastevski",
    "Jakimovski", "Gjorgievski", "Bozinovski", "Ilievski", "Arsovski"
]
last_names_female = [ln[:-1] + "ska" for ln in last_names_male]

# Generate 1000 unique people
people_set = set(macedonian_people)

while len(people_set) < 1000:
    if random.choice([True, False]):  # Male
        first = random.choice(male_names)
        last = random.choice(last_names_male)
        gender = "M"
    else:  # Female
        first = random.choice(female_names)
        last = random.choice(last_names_female)
        gender = "F"
    people_set.add((first, last, gender))

# Convert back to list
macedonian_people_extended = list(people_set)

# Save to text file in requested format
file_path = "macedonian_people.txt"
with open(file_path, "w", encoding="utf-8") as f:
    f.write("macedonian_people = [\n")
    for person in macedonian_people_extended:
        f.write(f'    {person},\n')
    f.write("]")

file_path
