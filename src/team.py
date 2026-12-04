"""Object representations of concepts crucial to my project."""

from collections.abc import Iterable, Iterator, Sized
from abc import ABC, abstractmethod
from typing import Optional

import sys

sys.path.append(".")


class Team(ABC):  # pylint: disable=too-many-instance-attributes
    """Represents a team playing in the FIRST Robotics Competition"""

    def __init__(self, year: Optional[int] = None) -> None:
        # Season statistics.
        self.year: Optional[int] = year
        self.matches_played = 0
        self.wins = 0
        self.losses = 0
        self.ties = 0
        self.average_score: Optional[float] = None
        self.score_std: Optional[float] = None
        self.average_win_score: Optional[float] = None
        self.average_loss_score: Optional[float] = None

    @property
    def record(self) -> str:
        """Gets the team's win-loss-tie record, e.g. "3-1-0"."""
        return f"{self.wins}-{self.losses}-{self.ties}"

    @property
    @abstractmethod
    def label(self) -> str:
        """Holds a label for a Team to reduce redundancy of reimplementing repr."""

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}({self.label}, year={self.year}, record={self.record}, "
            f"matches={self.matches_played}, avg={self.average_score}, std={self.score_std}, "
            f"avg_win={self.average_win_score}, avg_loss={self.average_loss_score})"
        )


class Robot(Team):
    """A robot competing in the FIRST Robotics Competition"""

    def __init__(self, name: str, number: int, active_last_season: bool, district: str):
        super().__init__()
        self.name = name
        self.active_last_season = active_last_season
        self.district = district
        if number < 1:
            raise ValueError("Team number must be a positive integer.")
        self.number = number

    def __eq__(self, other: object) -> bool:
        """Two `Robot`s are equal if they have the same number.
        The team names are non-unique, whereas numbers are unique discriminators"""
        if not isinstance(other, Robot):
            return NotImplemented
        return self.number == other.number

    @property
    def label(self) -> str:
        return f"{self.number} {self.name} "


class Alliance(Team, Iterable[Robot], Sized):
    """An alliance of 3 robots competing in the FIRST Robotics Competition"""

    def __init__(self, *robots: Robot) -> None:
        if (
            len(robots) == 0
            or len(robots) > 3
            or any(robot.year is None for robot in robots)
            or any(robot.year != robots[0].year for robot in robots)
        ):
            raise ValueError(
                "Invalid set of robots provided. Ensure you provided up to 3 unique robots, "
                "and all robots on the alliance competed in the provided year."
            )
        self.robots = robots
        super().__init__(year=self.robots[0].year)

    @property
    def label(self) -> str:
        """Gets the names of all robots in the alliance."""
        names = [f"{robot.label}" for robot in self.robots]
        return str(names)

    @classmethod
    def from_numbers(cls, year: int, *nums: int) -> Alliance:
        """Constructs an alliance from a set of team numbers.
        Args:
            year: int
                The year to get data from.
            robots: int
                Team numbers of robots to get

        """
        # Imported within method to prevent circular dependency
        from src.team_stats import load_robot  # pylint: disable=C0415

        if len(nums) == 0 or len(nums) > 3:
            raise ValueError(
                "Invalid set of robots provided. Ensure you provided up to 3 unique robots, "
                "and all robots on the alliance competed in the provided year."
            )
        try:
            robots: list[Robot] = [load_robot(n, year) for n in nums]
        except ValueError as ve:
            raise ValueError(
                f"One or more teams has no data for the year {year}."
            ) from ve

        return Alliance(*robots)

    def __eq__(self, other: object) -> bool:
        """Two `Alliance`s are equal if they contain the same robots."""
        if not isinstance(other, Alliance):
            return NotImplemented
        return self.robots == other.robots

    def __str__(self) -> str:
        return self.label

    def __iter__(self) -> Iterator[Robot]:
        """Returns an iterator over the robots in the alliance."""
        return iter(self.robots)

    def __len__(self) -> int:
        return len(self.robots)

    def __contains__(self, other: object) -> bool:
        if not isinstance(other, Robot):
            return False
        return other in self.robots
