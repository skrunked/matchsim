"""Object representations of concepts crucial to my project."""
class Team:
    """Represents a team playing in the FIRST Robotics Competition"""
    def __init__(self, name: str, number: int, active_last_season: bool, district: str) -> None:
        self.name = name
        self.number = number
        self.active_last_season = active_last_season
        self.district = district

    def __eq__(self, other: object) -> bool:
        """Two teams are equal if they have the same number.
        The team names are non-unique, whereas numbers are unique discriminators"""
        if not isinstance(other, Team):
            return NotImplemented
        return self.number == other.number

    def check_if_team_same_district(self, other: Team) -> bool:
        """ Checks if two teams are in the same district.
        Teams in the same district will generally compete at the same events."""
        return self.district == other.district
