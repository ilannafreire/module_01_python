"""Run every garden exercise and report its execution result."""

from pathlib import Path
import subprocess
import sys


EXERCISES = (
    "ex0/ft_garden_intro.py",
    "ex1/ft_garden_data.py",
    "ex2/ft_plant_growth.py",
    "ex3/ft_plant_factory.py",
    "ex4/ft_garden_security.py",
    "ex5/ft_plant_types.py",
    "ex6/ft_garden_analytics.py",
)


def run_exercises() -> int:
    """Run each exercise in its own Python process."""
    project_root = Path(__file__).parent
    failed_exercises = 0

    for exercise in EXERCISES:
        print(f"\n{'=' * 60}\nRunning {exercise}\n{'=' * 60}")
        result = subprocess.run([sys.executable, project_root / exercise])
        if result.returncode == 0:
            print(f"\nResult: PASS - {exercise}")
        else:
            failed_exercises += 1
            print(f"\nResult: FAIL - {exercise} (exit code {result.returncode})")

    print(f"\n{'=' * 60}")
    print(f"Exercises run: {len(EXERCISES)}")
    print(f"Passed: {len(EXERCISES) - failed_exercises}")
    print(f"Failed: {failed_exercises}")

    return 1 if failed_exercises else 0


if __name__ == "__main__":
    raise SystemExit(run_exercises())