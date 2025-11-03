
import itertools
from typing import TYPE_CHECKING, Final

from advent_of_code.util import load_data_matrix

if TYPE_CHECKING:
    from collections.abc import Generator

DAY: Final[int] = 2

def _check_valid_line(line: list[int]) -> bool:
    is_increasing = all(earlier < later for earlier, later in itertools.pairwise(line))
    is_decreasing = all(earlier > later for earlier, later in itertools.pairwise(line))

    if bool(is_decreasing) == bool(is_increasing):
        return False

    prev_num = line[0]
    for num in line[1:]:
        if not (1 <= abs(num - prev_num) <= 3):
            break
        prev_num = num
    else:
        return True

    return False

def _get_line_variations(line: list[int]) -> Generator[list[int]]:

    yield line

    for i in range(len(line)):
        variation = line[:i] + line[i + 1 :]
        yield variation

def main_part_one() -> None:
    lines = load_data_matrix(DAY)

    valid_count: int = 0

    for line in lines:
        if _check_valid_line(line):
            valid_count += 1

    print(f"Valid count: {valid_count}")

def main_part_two() -> None:
    lines = load_data_matrix(DAY)

    valid_count: int = 0

    for line in lines:
        for variation in _get_line_variations(line):
            if _check_valid_line(variation):
                valid_count += 1
                break

    print(f"Valid count: {valid_count}")


if __name__ == "__main__":
    main_part_one()
    main_part_two()
