"""Represents a match played in the FIRST Robotics Competition."""

import math

import sys

sys.path.append(".")

from src.team_stats import load_robot
from src.team import Alliance


def _alliance_score(alliance: Alliance) -> int:
    """Gets the provided alliance's predicted score.
    It's a very naïve way of calculating the score;
    simply takes the floor of the average score across all robots in the alliance.

    Args:
        alliance : Alliance
            The alliance to predict a score for.
    Returns:
        int: the predicted score for the alliance.
    """
    if any(robot.average_score is None for robot in alliance.robots):
        raise ValueError(
            f"One or more robots have no recorded matches for the year {alliance.year}."
        )

    validated_scores = [
        # Prune None values to prevent MyPy from complaining.
        # Any robot having None as its average score would already raise a ValueError.
        robot.average_score
        for robot in alliance.robots
        if robot.average_score is not None
    ]

    score = math.floor(sum(validated_scores) / len(alliance.robots))
    return score


def _record_results(a: Alliance, result: str, score: int) -> None:
    """Updates the the provided `Alliance` based on the result of the match.

    Args:
        a : Alliance
            The `Alliance` to record results for.
        result : str
        score : int

    """

    if result == "win":
        a.wins += 1
        a.average_win_score = (
            (a.average_win_score if a.average_win_score is not None else 0)
            * (a.wins - 1)
            + score
        ) / a.wins

    elif result == "loss":
        a.losses += 1
        a.average_loss_score = (
            (a.average_loss_score if a.average_loss_score is not None else 0)
            * (a.losses - 1)
            + score
        ) / a.losses

    elif result == "tie":
        a.ties += 1
    else:
        raise ValueError('Invalid match result. Must be "win", "loss", or "tie".')

    a.matches_played += 1
    a.average_score = (
        (a.average_score if a.average_score is not None else 0)
        * (a.matches_played - 1)
        + score
    ) / a.matches_played

    a.record = f"{a.wins}-{a.losses}-{a.ties}"


def simulate_match(red: Alliance, blue: Alliance) -> str:
    """Simulates a match between two alliances.
    Args:
        red : Alliance
            First alliance to use in the match simulation.
        blue : Alliance
            Second alliance to use in the match simulation.
    Returns:
        str: "red", "blue", or "tie", based on the outcome of the simulated match.
    """
    if red.year != blue.year:
        raise ValueError("Both alliances must be from the same year.")
    print(
        f"Simulating Match for {red.year} season!"
        f"\n Red Alliance: {red} \n Blue Alliance: {blue}"
    )

    red_score = _alliance_score(red)
    print(f"RED ALLIANCE SCORE: {red_score}")
    blue_score = _alliance_score(blue)
    print(f"BLUE ALLIANCE SCORE: {blue_score}")

    if red_score < blue_score:
        print("BLUE ALLIANCE WIN!")
        _record_results(red, "loss", red_score)
        _record_results(blue, "win", blue_score)
        return "blue"

    if red_score > blue_score:
        print("RED ALLIANCE WIN!")
        _record_results(red, "win", red_score)
        _record_results(blue, "loss", blue_score)
        return "red"

    print("TIE!")
    _record_results(red, "tie", red_score)
    _record_results(blue, "tie", blue_score)
    return "tie"


if __name__ == "__main__":
    r = Alliance(load_robot(157, 2023), load_robot(48, 2023), load_robot(3314, 2023))
    b = Alliance(load_robot(8544, 2023), load_robot(4041, 2023), load_robot(1153, 2023))
    print(simulate_match(r, b))
    print(f"{r!r}")
    print(f"{b!r}")
