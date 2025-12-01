from typing import Final

from advent_of_code.util import load_data

YEAR: Final[int] = 2025
DAY: Final[int] = 1


def main_part_one() -> None:
    lines = load_data(day=DAY, year=YEAR)
    current = 50
    hits = 0
    for line in lines:
        start = line[0]
        num = int(line[1:])
        match start:
            case "L":
                current -= num
            case "R":
                current += num
            case _:
                msg = f"Unknown direction: {start}"
                raise ValueError(msg)

        if current % 100 == 0:
            hits += 1

    print(f"Part One: {current}")
    print(f"Hits: {hits}")


def main_part_two() -> None:
    lines = load_data(day=DAY, year=YEAR)
    all_states = [50]
    current = 50
    for line in lines:
        start = line[0]
        num = int(line[1:])
        match start:
            case "L":
                for _ in range(num):
                    current -= 1
                    all_states.append(current)
            case "R":
                for _ in range(num):
                    current += 1
                    all_states.append(current)
            case _:
                msg = f"Unknown direction: {start}"
                raise ValueError(msg)

    hits = sum(1 for state in all_states if state % 100 == 0)

    print(f"Part Two: {current}")
    print(f"Hits: {hits}")


if __name__ == "__main__":
    main_part_one()
    main_part_two()
