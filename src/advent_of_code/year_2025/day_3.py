from typing import Final

from advent_of_code.util import SplitType, load_data_matrix, load_data_raw

DAY: Final[int] = 3
YEAR: Final[int] = 2025


def main_part_one() -> None:
    matrix = load_data_matrix(DAY, year=YEAR, type_=int, split_type=SplitType.NONE)
    total: int = 0
    for line in matrix:
        first_digit = max(line[:-1])
        first_digit_loc = line.index(first_digit)
        second_digit = max(line[first_digit_loc + 1 :])

        total += int(str(first_digit) + str(second_digit))

    print("Part One: ", total)


def main_part_two() -> None:
    matrix = load_data_matrix(DAY, year=YEAR, type_=int, split_type=SplitType.NONE)
    total: int = 0
    num_length = 12
    for line in matrix:
        if len(line) <= num_length:
            total += int("".join(str(digit) for digit in line))
            continue

        first_digit = max(line[:-num_length])
        last_digit_loc = line.index(first_digit)
        the_number: str = str(first_digit)

        for _ in range(num_length - 1):
            furthest_loc = -(num_length - len(the_number) - 1)
            if furthest_loc == 0:
                furthest_loc = None
            num_range = line[last_digit_loc + 1 : furthest_loc]
            digit = max(num_range)
            last_digit_loc = line.index(digit, last_digit_loc + 1)
            the_number += str(digit)

        total += int(the_number)

    print("Part Two: ", total)


if __name__ == "__main__":
    main_part_one()
    main_part_two()
