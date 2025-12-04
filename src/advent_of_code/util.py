from enum import Enum
from pathlib import Path
from shlex import split


class SplitType(Enum):
    WHITESPACE = 1
    NONE = 2
    COMMA = 3


def load_data(day: int, year: int) -> list[str]:
    input_path = (
        Path(__file__).parent.parent.parent
        / "data"
        / f"year-{year}"
        / f"day-{day}-input.txt"
    )
    with input_path.open("r") as file:
        lines = file.readlines()

    return [line.strip() for line in lines]


def load_data_raw(day: int, year: int) -> str:
    input_path = (
        Path(__file__).parent.parent.parent
        / "data"
        / f"year-{year}"
        / f"day-{day}-input.txt"
    )
    with input_path.open("r") as file:
        return file.read()


def load_data_matrix[T: str | int](
    day: int,
    year: int,
    type_: type[T] = int,
    split_type: SplitType = SplitType.WHITESPACE,
) -> list[list[T]]:
    lines = load_data(day, year)
    matrix: list[list[T]] = []
    for line in lines:
        match split_type:
            case SplitType.WHITESPACE:
                line_split = line.split()
            case SplitType.NONE:
                line_split = list(line)
            case SplitType.COMMA:
                line_split = line.split(",")
        if type_ is int:
            row = [int(char) for char in line_split if char]
            matrix.append(row)  # pyright: ignore[reportArgumentType]
        else:
            row = [char for char in line_split if char]
            matrix.append(row)  # pyright: ignore[reportArgumentType]

    return matrix


def load_string_matrix(day: int, year: int) -> list[list[str]]:
    lines = load_data(day, year)
    matrix: list[list[str]] = []
    for line in lines:
        row = [char for char in line if char.isalpha()]
        matrix.append(row)

    return matrix
