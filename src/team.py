"""Object representations of concepts crucial to my project."""

from typing import Optional


class Team:  # pylint: disable=too-many-instance-attributes
    """Represents a team playing in the FIRST Robotics Competition"""

    def __init__(self, year: Optional[int] = None) -> None:
        # Season statistics.
        self.year: Optional[int] = year
        self.matches_played = 0
        self.wins = 0
        self.losses = 0
        self.ties = 0
        self.record = f"{self.wins}-{self.losses}-{self.ties}"
        self.average_score: Optional[float] = None
        self.score_std: Optional[float] = None
        self.average_win_score: Optional[float] = None
        self.average_loss_score: Optional[float] = None

    # def __eq__(self, other: object) -> bool:
    #     """Two teams are equal if they have the same number.
    #     The team names are non-unique, whereas numbers are unique discriminators"""
    #     if not isinstance(other, Team):
    #         return NotImplemented
    #     return self.number == other.number

    def __repr__(self) -> str:
        return (
            f"record={self.wins}-{self.losses}-{self.ties}, "
            f"matches={self.matches_played}, avg={self.average_score}, std={self.score_std}, "
            f"avg_win={self.average_win_score}, avg_loss={self.average_loss_score})"
        )

    # def check_if_team_same_district(self, other: "Team") -> bool:
    #     """ Checks if two teams are in the same district.
    #     Teams in the same district will generally compete at the same events."""
    #     return self.district == other.district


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

    def __repr__(self) -> str:
        return (
            f"Robot({self.number} {self.name!r}, year={self.year}, "
            f"record={self.record}, "
            f"matches={self.matches_played}, avg={self.average_score}, std={self.score_std}, "
            f"avg_win={self.average_win_score}, avg_loss={self.average_loss_score})"
        )


class Alliance(Team):
    """An alliance of 3 robots competing in the FIRST Robotics Competition"""

    def __init__(self, *robots: Robot) -> None:
        self.robots = robots
        super().__init__(year=self.robots[0].year)

        if (
            len(robots) == 0
            or len(robots) > 3
            or any(robot.year is None for robot in robots)
            or any(robot.year != self.year for robot in robots)
        ):
            raise ValueError(
                "Invalid set of robots provided. Ensure you provided up to 3 unique robots, "
                "and all robots on the alliance competed in the provided year."
            )

    @property
    def robot_names(self) -> str:
        """Gets the names of all robots in the alliance."""
        names = [f"{robot.number} {robot.name}" for robot in self.robots]
        return str(names)

    def __str__(self) -> str:
        return self.robot_names

    def __repr__(self) -> str:
        return (
            f"Alliance({self.robot_names}, year={self.year}, "
            f"record={self.record}, "
            f"matches={self.matches_played}, avg={self.average_score}, std={self.score_std}, "
            f"avg_win={self.average_win_score}, avg_loss={self.average_loss_score})"
        )
