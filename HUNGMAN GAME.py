import random

# =====================================
# HANGMAN PRO - MULTI DOMAIN EDITION
# =====================================

words = {
    "python": "Programming",
    "computer": "Technology",
    "algorithm": "Programming",
    "developer": "Software",
    "database": "Technology",
    "network": "Technology",
    "artificial": "Artificial Intelligence",
    "machine": "Artificial Intelligence",
    "variable": "Programming",
    "function": "Programming",

    "football": "Sports",
    "cricket": "Sports",
    "badminton": "Sports",
    "volleyball": "Sports",
    "basketball": "Sports",

    "elephant": "Animal",
    "giraffe": "Animal",
    "kangaroo": "Animal",
    "dolphin": "Animal",
    "penguin": "Animal",

    "hospital": "Healthcare",
    "surgery": "Healthcare",
    "medicine": "Healthcare",
    "diagnosis": "Healthcare",
    "ambulance": "Healthcare",

    "satellite": "Space",
    "galaxy": "Space",
    "astronaut": "Space",
    "planetary": "Space",
    "telescope": "Space",

    "electricity": "Science",
    "photosynthesis": "Science",
    "molecule": "Science",
    "gravity": "Science",
    "velocity": "Science",

    "entrepreneur": "Business",
    "marketing": "Business",
    "investment": "Business",
    "economics": "Business",
    "management": "Business",

    "architecture": "Engineering",
    "automation": "Engineering",
    "robotics": "Engineering",
    "microcontroller": "Engineering",
    "manufacturing": "Engineering",

    "blockchain": "Technology",
    "cybersecurity": "Technology",
    "quantum": "Technology",
    "virtualization": "Technology",
    "cryptography": "Technology",

    "processor": "Computer Hardware",
    "keyboard": "Computer Hardware",
    "monitor": "Computer Hardware",
    "internet": "Technology",
    "software": "Technology"
}

# =====================================
# HINTS FOR EACH WORD (50 words × 5 hints)
# =====================================

hints = {
    "python": [
        "Popular programming language.",
        "Logo has two snakes.",
        "Used in AI and data science.",
        "Created by Guido van Rossum.",
        "Uses indentation for readability."
    ],
    "computer": [
        "Electronic device for processing data.",
        "Has CPU, memory, and storage.",
        "You're probably using one now.",
        "Can be desktop, laptop, or server.",
        "Runs software applications."
    ],
    "algorithm": [
        "Step-by-step procedure.",
        "Essential in programming.",
        "Used in sorting and searching.",
        "Mathematical foundation of CS.",
        "Can be optimized for efficiency."
    ],
    "developer": [
        "Writes and maintains code.",
        "Can specialize in web or mobile.",
        "Uses IDEs for coding.",
        "Works with programming languages.",
        "Also called a programmer."
    ],
    "database": [
        "Stores structured information.",
        "Examples: MySQL, MongoDB.",
        "Uses tables, rows, and columns.",
        "Can be relational or non-relational.",
        "Accessed using queries."
    ],
    "network": [
        "Connects computers together.",
        "Can be LAN or WAN.",
        "Uses routers and switches.",
        "Internet is a global one.",
        "Data travels in packets."
    ],
    "artificial": [
        "Often paired with intelligence.",
        "Simulates human thinking.",
        "Used in robotics.",
        "Helps in automation.",
        "Basis of modern AI."
    ],
    "machine": [
        "Can be learning or physical.",
        "Helps reduce human effort.",
        "Used in industries.",
        "AI uses this term.",
        "Operates with energy input."
    ],
    "variable": [
        "Stores data in programming.",
        "Has a name and value.",
        "Can be integer or string.",
        "Changes during execution.",
        "Essential in coding."
    ],
    "function": [
        "Reusable block of code.",
        "Takes input, returns output.",
        "Defined with def in Python.",
        "Helps modularize programs.",
        "Can be built-in or user-defined."
    ],

    "football": [
        "Played with a round ball.",
        "Popular worldwide sport.",
        "Goalposts at each end.",
        "Known as soccer in USA.",
        "FIFA World Cup is famous."
    ],
    "cricket": [
        "Bat-and-ball game.",
        "Popular in India and UK.",
        "Played with wickets.",
        "Has formats like Test and T20.",
        "Uses runs and overs."
    ],
    "badminton": [
        "Played with shuttlecock.",
        "Uses rackets.",
        "Indoor sport.",
        "Popular in Asia.",
        "Olympic sport."
    ],
    "volleyball": [
        "Played with a net.",
        "Teams hit ball over net.",
        "Uses six players per side.",
        "Beach version exists.",
        "Points scored by rallies."
    ],
    "basketball": [
        "Played with a hoop.",
        "Uses orange ball.",
        "NBA is famous league.",
        "Teams of five players.",
        "Invented by James Naismith."
    ],

    "elephant": [
        "Largest land animal.",
        "Has a trunk.",
        "Herbivore.",
        "Found in Africa and Asia.",
        "Symbol of wisdom."
    ],
    "giraffe": [
        "Tallest land animal.",
        "Has long neck.",
        "Herbivore.",
        "Spotted skin.",
        "Lives in Africa."
    ],
    "kangaroo": [
        "Native to Australia.",
        "Has a pouch.",
        "Jumps with strong legs.",
        "Marsupial animal.",
        "Symbol of Australia."
    ],
    "dolphin": [
        "Marine mammal.",
        "Very intelligent.",
        "Friendly to humans.",
        "Uses echolocation.",
        "Found in oceans."
    ],
    "penguin": [
        "Flightless bird.",
        "Lives in Antarctica.",
        "Black and white body.",
        "Excellent swimmer.",
        "Eats fish."
    ],

    "hospital": [
        "Place for treatment.",
        "Doctors and nurses work here.",
        "Has emergency ward.",
        "Provides healthcare.",
        "Ambulances bring patients."
    ],
    "surgery": [
        "Medical operation.",
        "Performed by surgeons.",
        "Can be minor or major.",
        "Requires anesthesia.",
        "Done in operating theatre."
    ],
    "medicine": [
        "Used to cure illness.",
        "Can be tablets or syrups.",
        "Prescribed by doctors.",
        "Pharmacy sells it.",
        "Science of healing."
    ],
    "diagnosis": [
        "Identifying disease.",
        "Doctors perform it.",
        "Uses tests and symptoms.",
        "Can be clinical or lab-based.",
        "First step in treatment."
    ],
    "ambulance": [
        "Emergency vehicle.",
        "Carries patients.",
        "Has siren and lights.",
        "Used in accidents.",
        "Medical staff inside."
    ],

    "satellite": [
        "Orbits Earth.",
        "Used for communication.",
        "Can be natural or artificial.",
        "Helps in GPS.",
        "Launched by rockets."
    ],
    "galaxy": [
        "Collection of stars.",
        "Milky Way is one.",
        "Contains planets.",
        "Billions exist in universe.",
        "Spiral or elliptical shapes."
    ],
    "astronaut": [
        "Travels to space.",
        "Wears spacesuit.",
        "Trains for missions.",
        "Works in spacecraft.",
        "Explores outer space."
    ],
    "planetary": [
        "Related to planets.",
        "Solar system term.",
        "Includes orbits.",
        "Astronomy studies it.",
        "Earth is one."
    ],
    "telescope": [
        "Used to see stars.",
        "Invented by Galileo.",
        "Optical instrument.",
        "Astronomers use it.",
        "Magnifies distant objects."
    ],

    "electricity": [
        "Powers devices.",
        "Flows in wires.",
        "Measured in volts.",
        "Discovered by Benjamin Franklin.",
        "Essential energy source."
    ],
    "photosynthesis": [
        "Process in plants.",
        "Uses sunlight.",
        "Produces oxygen.",
        "Chlorophyll is key.",
        "Makes glucose."
    ],
    "molecule": [
        "Smallest unit of compound.",
        "Made of atoms.",
        "Chemical structure.",
        "Can be organic or inorganic.",
        "Water is one."
    ],
    "gravity": [
        "Force of attraction.",
        "Discovered by Newton.",
        "Keeps planets in orbit.",
        "Pulls objects down.",
        "Measured in acceleration."
    ],
    "velocity": [
        "Speed with direction.",
        "Physics term.",
        "Measured in m/s.",
        "Vector quantity.",
        "Used in motion equations."
    ],

    "entrepreneur": [
        "Starts a business.",
        "Takes risks.",
        "Seeks profit.",
        "Innovator.",
        "Creates jobs."
    ],
    "marketing": [
        "Promotes products or services.",
        "Uses advertising campaigns.",
        "Targets specific audiences.",
        "Builds brand awareness.",
        "Key to business growth."
    ],
    "investment": [
        "Putting money to earn more.",
        "Can be stocks or real estate.",
        "Requires risk assessment.",
        "Generates returns over time.",
        "Foundation of wealth building."
    ],
    "economics": [
        "Study of money and resources.",
        "Analyzes supply and demand.",
        "Includes micro and macro.",
        "Essential for policy making.",
        "Understands market behavior."
    ],
    "management": [
        "Organizing people and resources.",
        "Leadership is key skill.",
        "Plans and executes goals.",
        "Used in all businesses.",
        "Ensures efficiency."
    ],

    "architecture": [
        "Design of buildings.",
        "Combines art and function.",
        "Requires structural knowledge.",
        "Uses blueprints and models.",
        "Creates living spaces."
    ],
    "automation": [
        "Automated system operation.",
        "Reduces human intervention.",
        "Used in factories.",
        "Increases efficiency.",
        "Key to modern industry."
    ],
    "robotics": [
        "Design of robots.",
        "Combines engineering and AI.",
        "Used in manufacturing.",
        "Can perform tasks autonomously.",
        "Future of automation."
    ],
    "microcontroller": [
        "Small computer on chip.",
        "Controls electronic devices.",
        "Used in IoT devices.",
        "Programmed with code.",
        "Essential in automation."
    ],
    "manufacturing": [
        "Producing goods industrially.",
        "Uses machines and factories.",
        "Creates mass products.",
        "Key to economy.",
        "Involves assembly lines."
    ],

    "blockchain": [
        "Distributed ledger technology.",
        "Used for cryptocurrencies.",
        "Immutable data records.",
        "Decentralized network.",
        "Secure transactions."
    ],
    "cybersecurity": [
        "Protects digital systems.",
        "Prevents hacking attacks.",
        "Uses encryption.",
        "Critical for businesses.",
        "Defends against threats."
    ],
    "quantum": [
        "Relates to quantum physics.",
        "Computers use qubits.",
        "Faster than classical.",
        "Revolutionary technology.",
        "Still emerging field."
    ],
    "virtualization": [
        "Creates virtual versions.",
        "Used for servers.",
        "Reduces hardware needs.",
        "Cloud computing base.",
        "Improves efficiency."
    ],
    "cryptography": [
        "Science of encryption.",
        "Secures communications.",
        "Uses mathematical algorithms.",
        "Protects data privacy.",
        "Essential for cybersecurity."
    ],

    "processor": [
        "Computer's brain chip.",
        "Processes instructions.",
        "CPU or GPU types.",
        "Measured in GHz.",
        "Determines speed."
    ],
    "keyboard": [
        "Typing input device.",
        "Has letters and numbers.",
        "Connects to computer.",
        "Mechanical or wireless.",
        "Essential for coding."
    ],
    "monitor": [
        "Displays computer output.",
        "LCD or LED screens.",
        "Measured in inches.",
        "Shows graphics and text.",
        "Essential for viewing."
    ],
    "internet": [
        "Global network system.",
        "Connects billions devices.",
        "Uses web and email.",
        "Requires connectivity.",
        "Revolutionized communication."
    ],
    "software": [
        "Computer programs and apps.",
        "Runs on hardware.",
        "Includes operating systems.",
        "Can be free or paid.",
        "Essential for functionality."
    ]
}

# =====================================
# MESSAGES
# =====================================

correct_messages = [
    "🎉 Great job!",
    "👏 Nice guess!",
    "🔥 Excellent!",
    "💪 Keep going!",
    "🚀 You're doing amazing!"
]

wrong_messages = [
    "🙂 Don't worry, try again!",
    "💪 You still have chances!",
    "🎯 Focus on the hint!",
    "🤔 Think carefully!",
    "🚀 Never give up!"
]

win_messages = [
    "🏆 Outstanding!",
    "🎉 Brilliant guessing!",
    "🔥 You are a word master!",
    "🚀 Excellent work!",
    "👏 Fantastic performance!"
]

# =====================================
# GAME FUNCTION
# =====================================

def play_hangman():

    score = 0

    print("\nChoose Difficulty Level")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty = input("Enter choice (1/2/3): ")

    if difficulty == "1":
        attempts = 8
    elif difficulty == "2":
        attempts = 6
    else:
        attempts = 4

    chosen_word = random.choice(list(words.keys()))
    category = words[chosen_word]

    guessed_letters = []
    word_hints = hints.get(chosen_word, []).copy()

    print("\n" + "=" * 60)
    print("🎮 HANGMAN PRO - MULTI DOMAIN EDITION")
    print("=" * 60)

    print(f"\n💡 Hint Category: {category}")
    print(f"❤️ Attempts Available: {attempts}")
    print("\nType 'quit' anytime to exit.")
    print("Type 'hint' to get a clue.\n")

    while attempts > 0:

        display_word = ""

        for letter in chosen_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("🔤 Guessed Letters:", " ".join(guessed_letters))
        print("🏆 Score:", score)

        if "_" not in display_word:
            print("\n" + random.choice(win_messages))
            print(f"🎉 Congratulations! You guessed '{chosen_word}'")
            print("🏆 Final Score:", score)
            return

        guess = input("\nEnter a letter: ").lower()

        if guess == "quit":
            print("👋 Thanks for playing!")
            return

        if guess == "hint":
            if word_hints:
                print("💡 Hint:", word_hints.pop(0))
            else:
                print("⚠️ No more hints available for this word.")
            continue

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in chosen_word:
            score += 10
            print(random.choice(correct_messages))
        else:
            attempts -= 1
            print(random.choice(wrong_messages))
            print(f"❌ Wrong Guess! Remaining Attempts: {attempts}")

    print("\n💀 GAME OVER!")
    print(f"✅ Correct Word: {chosen_word}")
    print("🏆 Final Score:", score)


# =====================================
# MAIN PROGRAM
# =====================================

print("=" * 60)
print("🎮 WELCOME TO HANGMAN PRO")
print("=" * 60)

player_name = input("Enter your name: ")

print(f"\nHello {player_name}! 👋")
print("Welcome to Hangman Pro.")
print("Guess the hidden word letter by letter.")
print("Use hints and score points.")
print("Good Luck! 🚀")

while True:

    play_hangman()

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print(f"\n👋 Thank you for playing, {player_name}!")
        print("Hope you enjoyed Hangman Pro!")
        break
