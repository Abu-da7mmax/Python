import ast
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

EXERCISES = Path(__file__).resolve().parents[1] / "MY_learnin_project"

with TemporaryDirectory() as folder:
    def run(name, inputs=""):
        result = subprocess.run(
            [sys.executable, str(EXERCISES / name)], input=inputs, cwd=folder,
            capture_output=True, text=True, timeout=5, check=True,
        )
        return result.stdout

    assert ast.literal_eval(run("day3.5.py")) == [0.5, 1.2, -0.3, 2.1]
    eof_output = run("day3.3.py")
    assert "Invalid input, try again" not in eof_output
    assert "50.0 Hz" in run("day3.3.py", "invalid\n50\n")
    assert "amp is 0.5" in run("day2.7.py")
    samples = [float(value) for value in run("day4.6_sin.py").strip().strip("[]").split()]
    assert len(samples) == 100 and samples[0] == 0.0 and abs(samples[5] - 1.0) < 1e-9
