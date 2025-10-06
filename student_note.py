print("""
1. Write new notes
2. View all notes
3. Add more notes
4. Count number of lines
5. Exit
""")
try:
    option = int(input("Select an option 1-5: "))

    if option == 1:
        note = input("Note: ")
        with open('student_note.txt', 'w') as f:
            f.write(note)
            print("Your note has been saved")
    elif option == 2:
        with open('student_note.txt', 'r') as f:
            for line in f:
                print(line, end='')
    elif option == 3:
        note = input("Add new note: ")
        with open('student_note.txt', 'a') as f:
            f.write('\n' + note)
            print("Your note has been added")

    elif option == 4:
        try:
            with open("student_note.txt", "r") as f:
                lines = f.readlines()
                print("Total number of lines:", len(lines), "\n")
        except FileNotFoundError:
            print("No notes found yet.\n")
    elif option == 5:
        print("Exiting...")
except ValueError:
    print("Input must be a number.")