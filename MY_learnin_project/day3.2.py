try:
    Amplitude = float(input("Enter the amplitude"))
    print(f"Amplitude = {Amplitude}")

except ValueError:
    print("Invalid Input")
except EOFError:
    print("No input provided.")