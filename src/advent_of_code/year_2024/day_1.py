from typing import Final

from advent_of_code.util import load_data_matrix

DAY: Final[int] = 1

def main_part_one() -> None:
    lines = load_data_matrix(DAY)

    total_distance: int = 0
    left: list[int] = []
    right: list[int] = []

    for line in lines:
        left.append(line[0])
        right.append(line[-1])

    left.sort()
    right.sort()

    if len(left) != len(right):
        raise ValueError("Left and right lists must be of the same length.")

    for left_i, right_i in zip(left, right, strict=False):
        total_distance += abs(left_i - right_i)

    print(f"Total distance: {total_distance}")

def main_part_two() -> None:
    lines = load_data_matrix(DAY)

    similar_distance: int = 0
    left: list[int] = []
    right: list[int] = []

    for line in lines:
        left.append(line[0])
        right.append(line[-1])

    if len(left) != len(right):
        raise ValueError("Left and right lists must be of the same length.")

    right_lookup: dict[int, int] = {}

    for num in right:
        if num in right_lookup:
            right_lookup[num] += 1
        else:
            right_lookup[num] = 1

    for num in left:
        similar_distance += num * right_lookup.get(num, 0)

    print(f"Similar distance: {similar_distance}")


if __name__ == "__main__":
    main_part_one()
    main_part_two()
