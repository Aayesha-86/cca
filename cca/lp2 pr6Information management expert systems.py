# Define a function that contains the expert system logic
def information_management_expert_system():

    # Display the title of the program
    print("Information Management Expert System")

    # Display different information management problems
    print("Select the type of information problem:")
    print("1. File storage issue")
    print("2. Data backup problem")
    print("3. Document search problem")
    print("4. Data security issue")

    # Ask the user to select a problem number
    # int() converts the entered value from string to integer
    choice = int(input("Enter problem number (1-4): "))

    # Rule 1:
    # If the user selects option 1, suggest a solution for file storage
    if choice == 1:
        print("Solution: Organize files into proper folders and use cloud storage.")

    # Rule 2:
    # If the user selects option 2, suggest a solution for data backup
    elif choice == 2:
        print("Solution: Use automatic backup systems or cloud backup services.")

    # Rule 3:
    # If the user selects option 3, suggest a solution for document searching
    elif choice == 3:
        print("Solution: Use keywords, tags, or metadata to search documents quickly.")

    # Rule 4:
    # If the user selects option 4, suggest a solution for data security
    elif choice == 4:
        print("Solution: Use encryption, strong passwords, and access control.")

    # If the user enters a number other than 1–4
    # display an invalid option message
    else:
        print("Invalid choice. Please try again.")


# Call the function so that the expert system program runs
information_management_expert_system()