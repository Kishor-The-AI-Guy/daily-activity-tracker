import json
from datetime import date

FILENAME = "daily_records.json"


def load_records():
    """Load past entries from the JSON file, or start fresh if no file exists."""
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_records(records):
    """Save all entries into the JSON file."""
    with open(FILENAME, "w") as file:
        json.dump(records, file, indent=4)


def add_entry(records):
    """Prompt the user for today's activity and save it."""
    today = str(date.today())
    print(f"\n--- 📝 Log Activity for {today} ---")

    activity = input("What did you do today? ").strip()
    category = input("Category (e.g., Coding, Fitness, Reading): ").strip()
    duration = input("Time spent (e.g., 1 hour, 45 mins): ").strip()

    entry = {
        "date": today,
        "activity": activity,
        "category": category,
        "duration": duration,
    }

    records.append(entry)
    save_records(records)
    print("✅ Saved successfully!\n")


def view_records(records):
    """Display all logged activities."""
    if not records:
        print("\n⚠️ No records found yet. Add your first entry!\n")
        return

    print("\n================ 📖 YOUR DAILY LOGS ================")
    for idx, item in enumerate(records, start=1):
        print(f"[{idx}] Date:     {item['date']}")
        print(f"    Category: {item['category']}")
        print(f"    Activity: {item['activity']}")
        print(f"    Duration: {item['duration']}")
        print("-" * 52)
    print()


def main():
    records = load_records()

    while True:
        print("=== 🚀 Daily Record Tracker ===")
        print("1. Add today's activity")
        print("2. View all past records")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_entry(records)
        elif choice == "2":
            view_records(records)
        elif choice == "3":
            print("\nGreat job tracking your work today! Goodbye! 👋")
            break
        else:
            print("❌ Invalid option. Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()