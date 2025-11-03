import re
from typing import Final

from advent_of_code.util import load_data_raw

DAY: Final[int] = 3

MUL_PATTERN: Final[re.Pattern[str]] = re.compile(r'mul\((\d+),\s*(\d+)\)')

def _evaluate_mul(line: str) -> int:
    matches = MUL_PATTERN.findall(line)
    total_sum: int = 0
    for match in matches:
        total_sum += int(match[0]) * int(match[1])

    return total_sum

def main_part_one() -> None:
    data = load_data_raw(DAY)

    total_sum = _evaluate_mul(data)

    print(f"Total sum of multiplications: {total_sum}")

def main_part_two() -> None:
    data = load_data_raw(DAY)
    lines =  data.split("don't()")

    total_sum = _evaluate_mul(lines[0])

    for line in lines[1:]:
        new_line = line.split("do()")
        if len(new_line) > 1:
            for do_line in new_line[1:]:
                total_sum += _evaluate_mul(do_line)


    print(f"Total sum of multiplications with conditions: {total_sum}")


if __name__ == "__main__":
    # main_part_one()
    main_part_two()
