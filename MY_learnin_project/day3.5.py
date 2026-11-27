from pathlib import Path

signal = []
signal_path = Path(__file__).with_name("signal.txt")

with signal_path.open(encoding="utf-8") as file:
    for line in file:
        value = float(line)
        signal.append(value)

print(signal)