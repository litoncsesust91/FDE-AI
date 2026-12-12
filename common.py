def options():
    while True:
        choice = input("Choose an option:\n1. Option 1\n2. Option 2\n3. Exit\n")
        if choice == 'Exit' or choice == '3':
            print("Exiting the program.")
            break
        elif choice == '1':
            for _ in range(3):
                print("You selected Option 1.")
        elif choice == '2':
            for _ in range(3):
                print("You selected Option 2.")
        else:
            print("Invalid choice. Please try again.")