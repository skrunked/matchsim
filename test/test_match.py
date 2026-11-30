"""Tests for match simulation"""

import sys
from typing import Optional

import pytest

sys.path.append('.')

from src.team import Alliance, Robot
from src.match import simulate_match


def _robot(number: int, average_score: Optional[float], year: int = 2023) -> Robot:
    """Builds a Robot with a season average without touching the dataset."""
    robot = Robot("TEST", number, True, "NE")
    robot.year = year
    robot.average_score = average_score
    return robot


def _alliance(*scores: Optional[float], year: int = 2023, start: int = 1) -> Alliance:
    """Builds an Alliance of robots with the given average scores."""
    return Alliance(*(_robot(start + i, score, year) for i, score in enumerate(scores)))


class TestMatch:
    """Tests for simulate_match."""
    def test_score_floors_mean(self) -> None:
        """tests that 10.0, 11.0 and 12.5 average to 11.17, which floors to 11"""
        red = _alliance(10.0, 11.0, 12.5)
        blue = _alliance(11.9, 11.9, 11.9, start=10)
        # Red floors to 11 and blue floors to 11, so a correct floor gives a tie.
        assert simulate_match(red, blue) == "tie"
        assert red.average_score == 11
        assert blue.average_score == 11

    def test_win_loss_updates_both_sides(self) -> None:
        """tests that the winner gets a win and the loser gets a loss"""
        red = _alliance(10.0, 11.0, 12.5)
        blue = _alliance(20.0, 20.0, 20.0, start=10)
        assert simulate_match(red, blue) == "blue"
        assert red.record == "0-1-0"
        assert red.average_loss_score == 11
        assert red.average_win_score is None
        assert blue.record == "1-0-0"
        assert blue.average_win_score == 20
        assert blue.average_loss_score is None
        assert red.matches_played == blue.matches_played == 1

    def test_tie_when_floored_scores_equal(self) -> None:
        """tests that a match is a tie when the floored scores are equal"""
        red = _alliance(15.0, 15.0, 15.9)
        blue = _alliance(15.0, 15.0, 15.0, start=10)
        assert simulate_match(red, blue) == "tie"
        assert red.record == blue.record == "0-0-1"
        assert red.average_score == blue.average_score == 15

    def test_running_averages_after_two_matches(self) -> None:
        """tests the running averages after a loss followed by a win"""
        red = _alliance(10.0, 11.0, 12.5)
        blue = _alliance(20.0, 20.0, 20.0, start=10)
        assert simulate_match(red, blue) == "blue"

        for robot in red.robots:
            robot.average_score = 30.0
        assert simulate_match(red, blue) == "red"

        assert red.record == blue.record == "1-1-0"
        assert red.matches_played == blue.matches_played == 2
        assert red.average_score == pytest.approx(20.5)
        assert red.average_win_score == 30
        assert red.average_loss_score == 11
        assert blue.average_score == pytest.approx(20.0)
        assert blue.average_win_score == 20
        assert blue.average_loss_score == 20

    def test_different_years(self) -> None:
        """tests that alliances from different years cannot play each other"""
        red = _alliance(10.0, 11.0, 12.5, year=2023)
        blue = _alliance(20.0, 20.0, 20.0, year=2022, start=10)
        with pytest.raises(ValueError):
            simulate_match(red, blue)

    def test_robot_without_average(self) -> None:
        """tests that a robot with no average score cannot play"""
        red = _alliance(10.0, None, 12.5)
        blue = _alliance(20.0, 20.0, 20.0, start=10)
        with pytest.raises(ValueError):
            simulate_match(red, blue)
