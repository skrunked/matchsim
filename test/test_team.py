"""Tests for Project files"""

import sys
sys.path.append('.')

from src.team import Team

class TestTeam:
    """Tests for the Team class."""
    def test_team_equality_different_numbers(self) -> None:
        """tests that two teams with the same name and different numbers are not equal"""
        assert Team("AZTECHS", 157, "True", "NE") != Team("AZTECHS", 12566, "True", "NE")

    def test_team_equality_same_number(self) -> None:
        """tests that two teams with the same name and the same number are  equal"""
        assert Team("AZTECHS", 157, "True", "NE") == Team("AZTECHS", 157, "True", "NE")

    def test_team_districts(self) -> None:
        """tests that two teams are in the same district"""
        assert Team("AZTECHS", 157, "True", "NE").check_if_team_same_district(
                    Team("AZTECHS", 12566, "True", "NE"))
