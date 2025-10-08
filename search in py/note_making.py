from datetime import datetime

def savenote():
    note = input("Write your note: ")
    time_stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    decorate = (
        "\n" + "="*50 + "\n"
        f" 🕒 {time_stamp}\n"
        f" 🗒️ {note}\n"
        + "="*50 + "\n"
    )

    with open("notes.txt", "a", encoding="utf-8") as file:
        file.write(decorate)
    
    print("\033[92m✅ Note saved successfully!\033[0m")

def viewnotes():
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            print("\n📓 All Notes:\n")
            print(file.read())
    except FileNotFoundError:
        print("❌ No notes found.")

def deletenote():
    keyword = input("Enter a keyword to delete the matching note: ").strip().lower()
    
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            notes = file.read().split("==================================================")

        updated_notes = []
        found = False

        for note in notes:
            if keyword not in note.lower():
                updated_notes.append(note)
            else:
                found = True

        if found:
            with open("notes.txt", "w", encoding="utf-8") as file:
                for note in updated_notes:
                    if note.strip():
                        file.write("=================================================="+note.strip()+"\n")
            print("\033[91m🗑️ Note deleted successfully!\033[0m")
        else:
            print("❌ No note found with that keyword.")

    except FileNotFoundError:
        print("❌ No notes file found.")

def updatenote():
    keyword = input("Enter a keyword to update a note: ").strip().lower()
    
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            notes = file.read().split("==================================================")

        updated_notes = []
        found = False

        for note in notes:
            if keyword in note.lower():
                print("\n📌 Found Note:")
                print("=================================================="+note.strip()+"\n")
                new_text = input("✏️ Enter updated note: ")
                time_stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                new_note = (
                    f"\n 🕒 {time_stamp}\n"
                    f" 🗒️ {new_text}\n"
                )
                updated_notes.append("\n" + new_note)
                found = True
            else:
                updated_notes.append(note)

        if found:
            with open("notes.txt", "w", encoding="utf-8") as file:
                for note in updated_notes:
                    if note.strip():
                        file.write("=================================================="+note.strip()+"\n")
            print("\033[94m✅ Note updated successfully!\033[0m")
        else:
            print("❌ No note found with that keyword.")

    except FileNotFoundError:
        print("❌ No notes file found.")

def main():
    while True:
        print("\n==== Notes Saver Menu ====")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Delete Note")
        print("4. Update Note")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            savenote()
        elif choice == "2":
            viewnotes()
        elif choice == "3":
            deletenote()
        elif choice == "4":
            updatenote()
        elif choice == "5":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice. Try again.")

main()
