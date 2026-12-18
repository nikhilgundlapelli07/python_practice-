
# DIGITAL DETECTIVE - MYSTERY INVESTIGATION SYSTEM

case = {
    "case_id": 101,
    "title": "The Missing Diamond",
    "location": "Royal Museum",
    "victim": "Museum Owner",
    "suspects": {
        "Alex": {
            "role": "Museum Manager",
            "evidence": ["Office key", "Financial problem"],
            "suspicion": 20
        },
        "John": {
            "role": "Security Guard",
            "evidence": ["Broken camera", "Fingerprint"],
            "suspicion": 30
        },
        "David": {
            "role": "Visitor",
            "evidence": ["Black gloves", "Diamond receipt"],
            "suspicion": 10
        }
    }
}

clues = [
    "Broken museum window",
    "Fingerprint near the diamond box",
    "Security camera was disabled",
    ["Black gloves", ["Diamond receipt", "Unknown shoeprint"]]
]

collected_clues = []


# 1. Display case information
def display_case():
    print("\n----- MYSTERY CASE -----")
    print("Case ID:", case["case_id"])
    print("Title:", case["title"])
    print("Location:", case["location"])
    print("Victim:", case["victim"])


# 2. Display available clues
def display_clues():
    print("\n----- AVAILABLE CLUES -----")

    for index, clue in enumerate(clues, start=1):
        print(index, clue)


# 3. Collect clues
def collect_clue():
    display_clues()

    choice = input("\nEnter clue name to collect: ")

    if choice in str(clues):
        collected_clues.append(choice)
        print("Clue collected successfully!")
    else:
        print("Clue not found!")


# 4. Recursive function to search nested evidence
def recursive_search(data, target):

    if isinstance(data, list):

        for item in data:
            result = recursive_search(item, target)

            if result:
                return True

        return False

    return data.lower() == target.lower() if isinstance(data, str) else False


# 5. Search for evidence
def search_evidence():

    target = input("Enter evidence name to search: ")

    if recursive_search(clues, target):
        print("Evidence found!")
    else:
        print("Evidence not found!")


# 6. Display suspects
def display_suspects():

    print("\n----- SUSPECTS -----")

    for name, details in case["suspects"].items():
        print("\nName:", name)
        print("Role:", details["role"])
        print("Evidence:", details["evidence"])
        print("Suspicion:", details["suspicion"])


# 7. Analyze suspects
def analyze_suspects():

    print("\n----- SUSPECT ANALYSIS -----")

    for name, details in case["suspects"].items():

        score = details["suspicion"]

        if "Fingerprint" in details["evidence"]:
            score += 30

        if "Black gloves" in details["evidence"]:
            score += 40

        if "Broken camera" in details["evidence"]:
            score += 20

        print(name, "Suspicion Score:", score)


# 8. Accuse a suspect
def accuse_suspect():

    guess = input("Who do you think stole the diamond? ")

    if guess.lower() == "david":
        print("\nCongratulations! You solved the mystery!")
        print("David was the thief.")
    else:
        print("\nWrong accusation!")
        print("The investigation is still open.")


# 9. Investigation report
def investigation_report():

    print("\n===== INVESTIGATION REPORT =====")
    print("Case:", case["title"])
    print("Collected clues:")

    if collected_clues:
        for clue in collected_clues:
            print("-", clue)
    else:
        print("No clues collected yet.")

    print("Total collected clues:", len(collected_clues))


# 10. Main menu
def main():

    while True:

        print("\n==============================")
        print("       DIGITAL DETECTIVE")
        print("==============================")

        print("1. View Mystery Case")
        print("2. View Available Clues")
        print("3. Collect Clues")
        print("4. Search Evidence")
        print("5. View Suspects")
        print("6. Analyze Suspects")
        print("7. Accuse a Suspect")
        print("8. Investigation Report")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            display_case()

        elif choice == "2":
            display_clues()

        elif choice == "3":
            collect_clue()

        elif choice == "4":
            search_evidence()

        elif choice == "5":
            display_suspects()

        elif choice == "6":
            analyze_suspects()

        elif choice == "7":
            accuse_suspect()

        elif choice == "8":
            investigation_report()

        elif choice == "9":
            print("Thank you for playing Digital Detective!")
            break

        else:
            print("Invalid choice! Try again.")


# Start the application
main()
