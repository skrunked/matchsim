"""A collection of score prediction models for match simulation."""

import sys

sys.path.append(".")
import math
import random
from abc import ABC, abstractmethod

from src.team import Alliance


class ScoreModel(ABC):  # pylint: disable=R0903
    """Represents a score prediction model."""

    @classmethod
    @abstractmethod
    def predict_score(cls, alliance: Alliance) -> int:
        """Predicts the score for the alliance based on a certain model."""


class SimpleAverageModel(ScoreModel):  # pylint: disable=R0903
    """A simple model which takes the average score of all 3 robots on an alliance."""

    @classmethod
    def predict_score(cls, alliance: Alliance) -> int:
        """Gets the provided alliance's predicted score.
        It's a very naïve way of calculating the score;
        simply takes the floor of the average score across all robots in the alliance.

        Args:
            alliance : Alliance
                The alliance to predict a score for.
        Returns:
            int: the predicted score for the alliance.
        """
        if any(robot.average_score is None for robot in alliance):
            raise ValueError(
                f"One or more robots have no recorded matches for the year {alliance.year}."
            )

        validated_scores = [
            # Prune None values to prevent MyPy from complaining.
            # Any robot having None as its average score would already raise a ValueError.
            robot.average_score
            for robot in alliance
            if robot.average_score is not None
        ]

        score = math.floor(sum(validated_scores) / len(alliance))
        return score


class GaussianRandomModel(ScoreModel):  # pylint: disable=R0903
    """A simple model which takes the average score of all 3 robots on an alliance."""

    @classmethod
    def predict_score(cls, alliance: Alliance) -> int:
        """Gets the provided alliance's predicted score.


        Args:
            alliance : Alliance
                The alliance to predict a score for.
        Returns:
            int: the predicted score for the alliance.
        """
        if any(
            (robot.average_score is None or robot.score_std is None) for robot in alliance
        ):
            raise ValueError(
                f"One or more robots have no recorded matches for the year {alliance.year}."
            )

        validated_scores = [
            # Prune None values to prevent MyPy from complaining.
            # Any robot having None as its average score would already raise a ValueError.
            random.gauss(robot.average_score, robot.score_std)
            for robot in alliance
            if robot.average_score is not None and robot.score_std is not None
        ]

        score = math.floor(sum(validated_scores) / len(alliance))
        return score
