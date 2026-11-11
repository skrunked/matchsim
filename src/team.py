"""Object representations of concepts crucial to my project."""
from typing import Optional


class Team:  # pylint: disable=too-many-instance-attributes
    """Represents a team playing in the FIRST Robotics Competition"""
    def __init__(self, name: str, number: int, active_last_season: bool, district: str) -> None:
        self.name = name
        self.active_last_season = active_last_season
        self.district = district
        if number < 1:
            raise ValueError("Team number must be a positive integer.")
        self.number = number

        # Season statistics; filled in by team_stats.load_team() for a given year
        self.year: Optional[int] = None
        self.matches_played = 0
        self.wins = 0
        self.losses = 0
        self.ties = 0
        self.average_score: Optional[float] = None
        self.average_win_score: Optional[float] = None
        self.average_loss_score: Optional[float] = None

    def __eq__(self, other: object) -> bool:
        """Two teams are equal if they have the same number.
        The team names are non-unique, whereas numbers are unique discriminators"""
        if not isinstance(other, Team):
            return NotImplemented
        return self.number == other.number

    def __repr__(self) -> str:
        return (f"Team({self.number} {self.name!r}, year={self.year}, "
                f"record={self.wins}-{self.losses}-{self.ties}, "
                f"matches={self.matches_played}, avg={self.average_score}, "
                f"avg_win={self.average_win_score}, avg_loss={self.average_loss_score})")

    def check_if_team_same_district(self, other: "Team") -> bool:
        """ Checks if two teams are in the same district.
        Teams in the same district will generally compete at the same events."""
        return self.district == other.district
