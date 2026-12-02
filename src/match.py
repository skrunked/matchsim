"""Represents a match played in the FIRST Robotics Competition."""

import sys

sys.path.append(".")

# from src.team_stats import load_robot
from src.team import Alliance
from src.score_predictor import ScoreModel, SimpleAverageModel, GaussianRandomModel


def _record_match_results(a: Alliance, result: str, score: int) -> None:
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
        (a.average_score if a.average_score is not None else 0) * (a.matches_played - 1)
        + score
    ) / a.matches_played


def simulate_match(
    red: Alliance,
    blue: Alliance,
    model: type[ScoreModel] = SimpleAverageModel,
    verbose: bool = False,
) -> str:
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
    if verbose:
        print(
            f"Simulating Match for {red.year} season!"
            f"\n Red Alliance: {red} \n Blue Alliance: {blue}"
        )

    red_score = model.predict_score(red)
    blue_score = model.predict_score(blue)
    if verbose:
        print(f"RED ALLIANCE SCORE: {red_score}")
        print(f"BLUE ALLIANCE SCORE: {blue_score}")
    else:
        print(f"{red_score}-{blue_score}")

    if red_score < blue_score:
        if verbose:
            print("BLUE ALLIANCE WIN!")
        _record_match_results(red, "loss", red_score)
        _record_match_results(blue, "win", blue_score)
        return "blue"

    if red_score > blue_score:
        if verbose:
            print("RED ALLIANCE WIN!")
        _record_match_results(red, "win", red_score)
        _record_match_results(blue, "loss", blue_score)
        return "red"

    if verbose:
        print("TIE!")
    _record_match_results(red, "tie", red_score)
    _record_match_results(blue, "tie", blue_score)
    return "tie"


if __name__ == "__main__":
    # r = Alliance(load_robot(157, 2023), load_robot(48, 2023), load_robot(3314, 2023))
    # b = Alliance(load_robot(8544, 2023), load_robot(4041, 2023), load_robot(1153, 2023))
    r = Alliance.from_numbers(2023, 157, 48, 3314)
    b = Alliance.from_numbers(2023, 8544, 4041, 1153)

    print(simulate_match(r, b, GaussianRandomModel))
    print(f"{r!r}")
    print(f"{b!r}")
