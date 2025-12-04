from typing import Final

from advent_of_code.util import SplitType, load_data_matrix

DAY: Final[int] = 4
YEAR: Final[int] = 2025


def _check_neighbour_count(
    matrix: list[list[str]],
    start_row: int,
    start_col: int,
    symbol: str,
    symbol_limit: int = 4,
) -> bool:
    found: int = 0
    all_directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
        (-1, -1),
        (-1, 1),
        (1, -1),
        (1, 1),
    ]

    for row, col in all_directions:
        neigh_row = start_row + row
        neigh_col = start_col + col
        if (
            0 <= neigh_row < len(matrix)
            and 0 <= neigh_col < len(matrix[0])
            and matrix[neigh_row][neigh_col] == symbol
        ):
            found += 1

    return found < symbol_limit


def main_part_one() -> None:
    matrix = load_data_matrix(DAY, year=YEAR, type_=str, split_type=SplitType.NONE)
    total_found: int = 0
    symbol = "@"

    for row in range(len(matrix)):
        for col in range(len(matrix[0])):
            if matrix[row][col] == symbol and _check_neighbour_count(
                matrix, row, col, symbol
            ):
                total_found += 1

    print(f"Part One: {total_found}")


def main_part_two() -> None:
    current_matrix = load_data_matrix(
        DAY, year=YEAR, type_=str, split_type=SplitType.NONE
    )
    next_round_matrix = current_matrix.copy()
    total_found: int = 0
    found_this_round: int | None = None
    symbol = "@"

    while found_this_round is None or found_this_round > 0:
        found_this_round = 0
        for row in range(len(current_matrix)):
            for col in range(len(current_matrix[0])):
                if current_matrix[row][col] == symbol and _check_neighbour_count(
                    current_matrix, row, col, symbol
                ):
                    next_round_matrix[row][col] = "x"
                    found_this_round += 1
                    total_found += 1

        # for row in range(len(current_matrix)):
        #     for col in range(len(current_matrix[0])):
        #         print(current_matrix[row][col], end="")
        #     print()
        # print("----- End of Round -----")
        current_matrix = next_round_matrix.copy()
        for row in range(len(current_matrix)):
            for col in range(len(current_matrix[0])):
                if current_matrix[row][col] == "x":
                    current_matrix[row][col] = "."

    print(f"Part Two: {total_found}")


if __name__ == "__main__":
    main_part_one()
    main_part_two()
