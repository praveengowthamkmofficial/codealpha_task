import datetime
import random

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? It left its Windows open.",
    "Why do Java developers wear glasses? Because they don't C#."
]

quotes = [
    "Success is the sum of small efforts repeated every day.",
    "Every expert was once a beginner.",
    "Your future is created by what you do today."
]

facts = [
    "Python was named after Monty Python.",
    "The first programmer was Ada Lovelace.",
    "Email existed before the Web."
]

goal = ""
favorite_subject = ""

def help_menu():
    print("""
=== BARRY HELP ===
Talk naturally:
- Hi Barry
- How are you?
- What's the time?
- What's today's date?
- Tell me a joke
- Give me motivation
- I'm stressed
- I'm bored
- Can you help me study?
- Exam tips
- Career advice
- Set goal
- Show goal
- My favorite subject is Python
- What is my favorite subject?
- Quiz
- Interview question
- Calculator
- Calculate age
- Play game
- Fact
- Weather
- Bye
""")

def quiz():
    questions = [
        ("What does CPU stand for?", "central processing unit"),
        ("Capital of India?", "new delhi"),
        ("Best language for this chatbot?", "python")
    ]
    q, a = random.choice(questions)
    print("Barry:", q)
    ans = input("You: ").lower().strip()
    if ans == a:
        print("Barry: Correct! 🎉")
    else:
        print("Barry: Good try. Answer:", a)

def game():
    num = random.randint(1, 20)
    print("Barry: Guess a number between 1 and 20")
    while True:
        try:
            g = int(input("You: "))
            if g == num:
                print("Barry: You got it! 🎉")
                break
            elif g < num:
                print("Barry: Too low.")
            else:
                print("Barry: Too high.")
        except:
            print("Barry: Enter a valid number.")

def calculator():
    expr = input("Barry: Enter expression (e.g. 5+3):\nYou: ")
    try:
        print("Barry: Answer =", eval(expr))
    except:
        print("Barry: Invalid expression.")

def age_calculator():
    try:
        year = int(input("Barry: Enter your birth year:\nYou: "))
        age = datetime.datetime.now().year - year
        print(f"Barry: You are approximately {age} years old.")
    except:
        print("Barry: Please enter a valid year.")

def main():
    global goal, favorite_subject

    print("="*60)
    print("🤖 BARRY - AI STUDENT FRIEND")
    print("="*60)

    name = input("Barry: Hey! What's your name?\nYou: ")
    print(f"Barry: Nice to meet you, {name}! 😊")

    while True:
        user = input(f"{name}: ").lower().strip()

        if any(x in user for x in ["hello", "hi", "hey"]):
            print(f"Barry: Hey {name}! How's your day going? 😊")

        elif "how are you" in user:
            print("Barry: I'm doing great! Thanks for asking. 😄")

        elif "good morning" in user:
            print(f"Barry: Good morning, {name}! ☀️")

        elif "good night" in user:
            print(f"Barry: Good night, {name}! 🌙")

        elif "time" in user:
            print("Barry:", datetime.datetime.now().strftime("%I:%M %p"))

        elif "date" in user:
            print("Barry:", datetime.datetime.now().strftime("%d-%m-%Y"))

        elif "day" in user:
            print("Barry:", datetime.datetime.now().strftime("%A"))

        elif "joke" in user:
            print("Barry:", random.choice(jokes))

        elif "motivat" in user or "quote" in user:
            print("Barry:", random.choice(quotes))

        elif "fact" in user:
            print("Barry:", random.choice(facts))

        elif "weather" in user:
            print("Barry: It's a simulated forecast: Sunny ☀️")

        elif "stressed" in user or "sad" in user or "depressed" in user:
            print("Barry: Take a break, drink water, and focus on one step at a time. ❤️")

        elif "bored" in user:
            print("Barry: Want a joke, quiz, or game? 😄")

        elif "study" in user:
            print("Barry: Study consistently, take notes, and revise regularly.")

        elif "exam" in user:
            print("Barry: Practice previous papers and sleep well before exams.")

        elif "career" in user:
            print("Barry: Build projects, learn skills, and maintain a GitHub profile.")

        elif user == "set goal":
            goal = input("Barry: What's your goal?\nYou: ")
            print("Barry: Goal saved!")

        elif user == "show goal":
            print("Barry: Your goal is:", goal if goal else "No goal saved yet.")

        elif user.startswith("my favorite subject is"):
            favorite_subject = user.replace("my favorite subject is", "").strip()
            print("Barry: I'll remember that!")

        elif "favorite subject" in user:
            print("Barry: Your favorite subject is", favorite_subject if favorite_subject else "not set yet.")

        elif "quiz" in user:
            quiz()

        elif "interview" in user:
            print("Barry: What is the difference between a list and a tuple in Python?")

        elif "calculator" in user:
            calculator()

        elif "calculate age" in user or "age" == user:
            age_calculator()

        elif "play game" in user or "game" == user:
            game()

        elif "python" == user:
            print("Barry: Python is a powerful and beginner-friendly programming language.")

        elif "ai" == user:
            print("Barry: AI stands for Artificial Intelligence.")

        elif "help" in user:
            help_menu()

        elif "thanks" in user or "thank you" in user:
            print("Barry: Anytime! 😊")

        elif user in ["bye", "exit", "quit"]:
            print(f"Barry: Goodbye {name}! 👋")
            break

        else:
            print("Barry: I didn't quite understand that. Type 'help' to see what I can do.")

if __name__ == "__main__":
    main()

