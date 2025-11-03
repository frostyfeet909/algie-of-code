from abc import ABC, abstractmethod


class AdventSolution(ABC):
    """Base class for Advent of Code solutions."""

    YEAR: int
    DAY: int
    PART: int

    @staticmethod
    @abstractmethod
    def solve(data_file_path: str) -> int:
        """Solve the Advent of Code problem."""
        raise NotImplementedError
