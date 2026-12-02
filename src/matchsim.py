"""Terminal experience for running the match simulator."""

import sys

sys.path.append(".")

from src.match import simulate_match
from src.score_predictor import GaussianRandomModel
from src.team import Alliance


def main() -> None:
    """Main function for running the match simulator."""
    print("=======================================================================")
    print("ver 0.4alpha - project checkin 5")
    print("   ___________  ___________/  /________  /  /___________(__)__________")
    print("  /  _    _   \\/  ___  /__   ___/  ____\\/  __   /   ___/  /  _    _   \\")
    print(" /  / /  / /  /  /__/  | /  /__/  /____/  / /  /___   )  /  / /  / /  /")
    print("/__/ /__/ /__/\\_____/\\__\\\\_____\\______/__/ /__/______/__/__/ /__/ /__/")
    print("")
    print("=======================================================================")
    try:
        y = int(input("Please enter a year: "))

        ra = input("Please enter 3 team numbers: ").split()
        r1, r2, r3 = int(ra[0]), int(ra[1]), int(ra[2])
        red = Alliance.from_numbers(y, r1, r2, r3)
        print(f"RED alliance created! {red}")

        ba = input("Please enter 3 team numbers: ").split()
        b1, b2, b3 = int(ba[0]), int(ba[1]), int(ba[2])
        blue = Alliance.from_numbers(y, b1, b2, b3)
        print(f"BLUE alliance created! {blue}")

        m = int(input("How many matches would you like to simulate?: "))
        if m < 0:
            raise ValueError("Match count must be at least 1.")

    except ValueError as ve:
        raise ValueError(
            f"Invalid team provided. Please ensure the team exists and competed in {y}"
        ) from ve
    for _ in range(m):
        simulate_match(red, blue, GaussianRandomModel)

    if red.wins == blue.wins:
        tb = input("The two alliances tied! Run a tiebreaker? (y/n)")
        if tb.casefold() == "y":
            simulate_match(red, blue, GaussianRandomModel)

    print("Simulation complete!")

    print(f"RED wins: {red.wins}")
    print(f"BLUE wins: {blue.wins}")
    if red.wins > blue.wins:
        print("RED alliance wins the tournament!")
    if red.wins < blue.wins:
        print("BLUE alliance wins the tournament!")
    if red.wins == blue.wins:
        print("The two alliances tied!")

    print(f"{red!r}")
    print(f"{blue!r}")


if __name__ == "__main__":
    main()
