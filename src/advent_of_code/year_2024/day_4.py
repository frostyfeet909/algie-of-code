from typing import Final

from advent_of_code.util import load_string_matrix

DAY: Final[int] = 4
FIRST_WORD: Final[str] = "XMAS"
SECOND_WORD: Final[str] = "MAS"

def _check_for_word_from_pos(matrix: list[list[str]], found_matrix: list[list[str]], word: str, start_row: int, start_col: int) -> int:
    found: int = 0
    # Vertical
    for row in range(start_row, start_row + len(word)):
        if row >= len(matrix):
            break
        if matrix[row][start_col] != word[row - start_row]:
            break
    else:
        found += 1
        for row in range(start_row, start_row + len(word)):
            found_matrix[row][start_col] = word[row - start_row]

    for row in range(start_row, start_row - len(word), -1):
        if row < 0:
            break
        if matrix[row][start_col] != word[-row + start_row]:
            break
    else:
        found += 1
        for row in range(start_row, start_row - len(word), -1):
            found_matrix[row][start_col] = word[start_row - row]

    # Horizontal
    for col in range(start_col, start_col + len(word)):
        if col >= len(matrix[0]):
            break
        if matrix[start_row][col] != word[col - start_col]:
            break
    else:
        found += 1
        for col in range(start_col, start_col + len(word)):
            found_matrix[start_row][col] = word[col - start_col]

    for col in range(start_col, start_col - len(word), -1):
        if col < 0:
            break
        if matrix[start_row][col] != word[-col + start_col]:
            break
    else:
        found += 1
        for col in range(start_col, start_col - len(word), -1):
            found_matrix[start_row][col] = word[start_col - col]

    # Diagonal
    for offset in range(len(word)):
        row = start_row + offset
        col = start_col + offset
        if row >= len(matrix) or col >= len(matrix[0]):
            break
        if matrix[row][col] != word[offset]:
            break
    else:
        found += 1
        for offset in range(len(word)):
            row = start_row + offset
            col = start_col + offset
            found_matrix[row][col] = word[offset]

    for offset in range(len(word)):
        row = start_row - offset
        col = start_col - offset
        if row < 0 or col < 0:
            break
        if matrix[row][col] != word[offset]:
            break
    else:
        found += 1
        for offset in range(len(word)):
            row = start_row - offset
            col = start_col - offset
            found_matrix[row][col] = word[offset]

    for offset in range(len(word)):
        row = start_row + offset
        col = start_col - offset
        if row >= len(matrix) or col < 0:
            break
        if matrix[row][col] != word[offset]:
            break
    else:
        found += 1
        for offset in range(len(word)):
            row = start_row + offset
            col = start_col - offset
            found_matrix[row][col] = word[offset]

    for offset in range(len(word)):
        row = start_row - offset
        col = start_col + offset
        if row < 0 or col >= len(matrix[0]):
            break
        if matrix[row][col] != word[offset]:
            break
    else:
        found += 1
        for offset in range(len(word)):
            row = start_row - offset
            col = start_col + offset
            found_matrix[row][col] = word[offset]

    return found

def main_part_one() -> None:
    matrix = load_string_matrix(DAY)

    total_found: int = 0
    found_matrix = [["." for _ in range(len(matrix[0]))] for _ in range(len(matrix))]

    for row in range(len(matrix)):
        for col in range(len(matrix[0])):
            found = _check_for_word_from_pos(matrix, found_matrix, FIRST_WORD, row, col)
            total_found += found

    print(f"Total occurrences of {FIRST_WORD}: {total_found}")
    for row in found_matrix:
        print("".join(row))

def main_part_two() -> None:
    matrix = load_string_matrix(DAY)

    total_found: int = 0
    found_matrix = [["." for _ in range(len(matrix[0]))] for _ in range(len(matrix))]

    for row in range(len(matrix)):
        for col in range(len(matrix[0])):
            found = _check_for_word_from_pos(matrix, found_matrix, SECOND_WORD, row, col)
            total_found += found

    print(f"Total occurrences of {SECOND_WORD}: {total_found}")
    for row in found_matrix:
        print("".join(row))

if __name__ == "__main__":
    main_part_one()
