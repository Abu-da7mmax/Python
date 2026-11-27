def calculate_period(frequency):
    if frequency <= 0:
        raise ValueError("Frequency must be positive.")
    period = 1 / frequency
    return period

a = calculate_period(50)

print(a)
