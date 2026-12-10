#!/usr/bin/env python3
"""Pet Care Bot - gives feeding, exercise and care advice for your pet."""
PETS = {
    "dog": {"meals": 2, "exercise": "30-60 minutes of walks and play daily",
            "tips": ["Give fresh water every day.", "Brush their coat once a week.", "Take them to the vet once a year."],
            "food": "dog food, rice, boiled chicken, carrots (never chocolate or grapes)"},
    "cat": {"meals": 2, "exercise": "15-30 minutes of play daily (toys, climbing)",
            "tips": ["Clean the litter box every day.", "Give fresh water every day.", "Take them to the vet once a year."],
            "food": "cat food, boiled fish or chicken (never milk in large amounts or onions)"},
    "bird": {"meals": 2, "exercise": "Free flight time in a safe room daily",
             "tips": ["Clean the cage every week.", "Give fresh water every day.", "Talk to them - birds love company."],
             "food": "seeds, fresh fruit, vegetables (never avocado or chocolate)"},
    "fish": {"meals": 2, "exercise": "Swimming space - keep the tank clean and uncrowded",
             "tips": ["Change part of the tank water weekly.", "Do not overfeed - a pinch is enough.", "Keep the tank away from direct sunlight."],
             "food": "fish flakes or pellets, in small amounts"},
    "rabbit": {"meals": 2, "exercise": "2-3 hours of hopping and exploring daily",
               "tips": ["Give hay every day - it is the most important food.", "Clean their hutch weekly.", "Handle them gently and calmly."],
               "food": "hay, leafy greens, carrots in small amounts"},
}

def care_plan(pet, name, age):
    info = PETS[pet]
    print(f"\n--- Care Plan for {name} the {pet.title()} (age {age}) ---")
    print(f"Food: {info['food']}")
    print(f"Meals per day: {info['meals']}")
    print(f"Exercise: {info['exercise']}")
    print("Daily care tips:")
    for tip in info["tips"]:
        print(f"  - {tip}")
    if age < 1:
        print("Note: a young pet needs extra gentle handling and more frequent small meals.")
    elif age > 8:
        print("Note: an older pet needs softer food, shorter exercise and regular vet check-ups.")

def main():
    print("=== Pet Care Bot ===")
    print("I help you look after your pet. Pets: dog, cat, bird, fish, rabbit")
    print("Type 'quit' at any prompt to exit.\n")
    try:
        while True:
            pet = input("What pet do you have? ").strip().lower()
            if pet in ("quit", "exit", "bye"):
                print("Give your pet a pat from me!")
                break
            if pet not in PETS:
                print(f"I know: {', '.join(PETS)}.")
                continue
            name = input("Your pet's name: ").strip() or "Buddy"
            if name.lower() in ("quit", "exit", "bye"):
                break
            try:
                age = float(input("Your pet's age in years: "))
            except ValueError:
                age = 1
                print("Using age 1.")
            care_plan(pet, name, age)
            again = input("\nCare plan for another pet? (yes/no): ").strip().lower()
            if again not in ("yes", "y"):
                print("Give your pet a pat from me!")
                break
    except (EOFError, KeyboardInterrupt):
        print("\nGive your pet a pat from me!")

if __name__ == "__main__":
    main()
