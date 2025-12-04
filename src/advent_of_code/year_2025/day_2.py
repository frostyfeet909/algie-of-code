from functools import cache
from typing import Final

from advent_of_code.util import SplitType, load_data_matrix, load_data_raw

DAY: Final[int] = 2
YEAR: Final[int] = 2025


@cache
def _check_number_is_repeat_once(number: str) -> bool:
    if len(number) % 2 != 0:
        return False

    return number[: len(number) // 2] == number[len(number) // 2 :]


@cache
def _check_number_is_repeat_twice(number: str) -> bool:
    for i in range(1, len(number) // 2 + 1):
        variation = number[:i]

        splits = number.split(variation)
        if all(split == "" for split in splits):
            return True

    return False


def main_part_one() -> None:
    matrix = load_data_raw(DAY, year=YEAR)
    ranges = matrix.split(",")
    total: int = 0
    for num_range in ranges:
        start, end = num_range.split("-")
        for number in range(int(start), int(end) + 1):
            str_number = str(number)
            if _check_number_is_repeat_once(str_number):
                total += number

    print("Part One: ", total)


def main_part_two() -> None:
    matrix = load_data_raw(DAY, year=YEAR)
    ranges = matrix.split(",")
    total: int = 0
    for num_range in ranges:
        start, end = num_range.split("-")
        for number in range(int(start), int(end) + 1):
            str_number = str(number)
            if _check_number_is_repeat_twice(str_number):
                total += number

    print("Part Two: ", total)


if __name__ == "__main__":
    main_part_one()
    main_part_two()
