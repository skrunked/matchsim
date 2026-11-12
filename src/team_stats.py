"""Builds Robot objects with season statistics from the Statbotics V3 dataset in res/."""
import sys
from pathlib import Path
from typing import Optional

import pandas as pd

sys.path.append('.')

from src.team import Robot

DATA_DIR = Path(__file__).resolve().parent.parent / "res" / "Statbotics V3"
ALLIANCE_SLOTS = {
    "red": ["red_1", "red_2", "red_3"],
    "blue": ["blue_1", "blue_2", "blue_3"],
}
MATCH_COLUMNS = (["year", "status", "winner", "red_score", "blue_score"]
                 + ALLIANCE_SLOTS["red"] + ALLIANCE_SLOTS["blue"])


def _mean(scores: "pd.Series[float]") -> Optional[float]:
    """Gets the mean of the provided match scores. 
    Args:
        scores: pd.Series[float]
            Match scores.
    Returns:
        Optional[float]: the mean rounded to two places, or None if there are no scores."""
    if scores.empty:
        return None
    return round(float(scores.mean()), 2)

def _standard_deviation(scores: "pd.Series[float]") -> Optional[float]:
    """Gets the standard deviation of the provided match scores. 
    Args:
        scores: pd.Series[float]
            Match scores.
    Returns:
        Optional[float]: the standard deviation rounded to two places, 
        or None if there are no scores."""
    if scores.empty:
        return None
    return round(float(scores.std()), 2)


def _team_match_scores(number: int, year: int, data_dir: Path) -> pd.DataFrame:
    """Gets a record of the matches played by the given team in the given year. 
    Args:
        number: int
            The team's numerical identifier.
        year: int
            The year to extract data from.
        data_dir: Path
            The location that the Statbotics V3 CSV files are stored in.
            Defaults to DATA_DIR.
    Returns:
        pd.DataFrame:
            one row per completed match the team played in that year, 
            with the team's alliance score and the match result from the team's perspective
            ("win", "loss", "tie", or "none" for matches with no winner).
    """
    matches = pd.read_csv(data_dir / "matches.csv", usecols=MATCH_COLUMNS, dtype=str)
    matches = matches[(matches["year"] == str(year)) & (matches["status"] == "Completed")]

    rows = []
    for alliance, slots in ALLIANCE_SLOTS.items():
        played = matches[(matches[slots] == str(number)).any(axis=1)]
        result = pd.Series("loss", index=played.index)
        result[played["winner"] == alliance] = "win"
        result[played["winner"] == "tie"] = "tie"
        result[played["winner"].isna()] = "none"
        rows.append(pd.DataFrame({
            "score": played[f"{alliance}_score"].astype(float),
            "result": result,
        }))
    return pd.concat(rows)


def load_robot(number: int, year: int, data_dir: Path = DATA_DIR) -> Robot:
    """Creates a Team for the given team number with its statistics for the given year.
    Args:
        number: int
            The team's numerical identifier.
        year: int
            The year to extract data from.
        data_dir: Path
            The location that the Statbotics V3 CSV files are stored in.
            Defaults to DATA_DIR.
    Raises:
        ValueError if the team did not compete in that year."""
    team_years = pd.read_csv(data_dir / "team_years.csv",
                             usecols=["year", "team", "name", "district"],
                             dtype={"team": str})
    team_rows = team_years[team_years["team"] == str(number)]
    season = team_rows[team_rows["year"] == year]
    if season.empty:
        raise ValueError(f"Team {number} has no data for {year}.")

    district = season["district"].iloc[0]
    team = Robot(name=str(season["name"].iloc[0]),
                number=number,
                active_last_season=bool((team_rows["year"] == year - 1).any()),
                district="" if pd.isna(district) else str(district))

    scores = _team_match_scores(number, year, data_dir)
    team.year = year
    team.matches_played = len(scores)
    team.wins = int((scores["result"] == "win").sum())
    team.losses = int((scores["result"] == "loss").sum())
    team.ties = int((scores["result"] == "tie").sum())
    team.record = f"{team.wins}-{team.losses}-{team.ties}"
    team.average_score = _mean(scores["score"])
    team.score_std = _standard_deviation(scores["score"])
    team.average_win_score = _mean(scores.loc[scores["result"] == "win", "score"])
    team.average_loss_score = _mean(scores.loc[scores["result"] == "loss", "score"])
    return team

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python src/team_stats.py <team number> <year>")
        sys.exit(1)
    print(load_robot(int(sys.argv[1]), int(sys.argv[2])))
