"""Tests for Project files"""

import sys
from typing import Optional

import pytest

sys.path.append(".")

from src.team import Alliance, Robot


def _robot(number: int, year: Optional[int]) -> Robot:
    """Builds a Robot for the given year without touching the dataset."""
    robot = Robot("TEST", number, True, "NE")
    robot.year = year
    return robot


class TestRobot:
    """Tests for the Robot class."""

    def test_team_equality_different_numbers(self) -> None:
        """tests that two teams with the same name and different numbers are not equal"""
        assert _robot(157, 2023) != _robot(12566, 2023)

    def test_team_equality_same_number(self) -> None:
        """tests that two teams with the same name and the same number are  equal"""
        assert _robot(157, 2023) == _robot(157, 2023)


class TestAlliance:
    """Tests for the Alliance class."""

    def test_alliance_same_year(self) -> None:
        """tests that an alliance builds from robots that share a year"""
        robots = (_robot(157, 2023), _robot(48, 2023), _robot(3314, 2023))
        alliance = Alliance(*robots)
        assert alliance.year == 2023
        assert alliance.robots == robots

    def test_alliance_mixed_years(self) -> None:
        """tests that an alliance rejects robots from different years"""
        with pytest.raises(ValueError):
            Alliance(_robot(157, 2023), _robot(48, 2022), _robot(3314, 2023))

    def test_alliance_robot_without_year(self) -> None:
        """tests that an alliance rejects a robot whose year is None"""
        with pytest.raises(ValueError):
            Alliance(_robot(157, 2023), _robot(48, None), _robot(3314, 2023))

    def test_alliance_empty(self) -> None:
        """tests that an alliance rejects being built with no robots"""
        with pytest.raises(ValueError):
            Alliance()

    def test_alliance_starts_with_empty_record(self) -> None:
        """tests that a new alliance starts with a 0-0-0 record"""
        alliance = Alliance(_robot(157, 2023), _robot(48, 2023), _robot(3314, 2023))
        assert alliance.record == "0-0-0"
        assert alliance.matches_played == 0

    def test_alliance_equality_same_robots(self) -> None:
        """tests that two Alliances are equal when containing the same robots"""
        a1 = Alliance(_robot(157, 2023), _robot(48, 2023), _robot(3314, 2023))
        a2 = Alliance(_robot(157, 2023), _robot(48, 2023), _robot(3314, 2023))
        assert a1 == a2

    def test_alliance_equality_different_robots(self) -> None:
        """tests that two Alliances are not equal when containing different robots"""
        a1 = Alliance(_robot(157, 2023), _robot(48, 2023), _robot(3314, 2023))
        a2 = Alliance(_robot(4414, 2023), _robot(1323, 2023), _robot(4096, 2023))
        assert a1 != a2
