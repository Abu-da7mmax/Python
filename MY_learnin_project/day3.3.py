while True:
    try:
        frequency = float(input("Enter frequency: "))
        print(f"Frequency = {frequency} Hz")
        break

    except ValueError:
        print("Invalid input, try again")
    except EOFError:
        break