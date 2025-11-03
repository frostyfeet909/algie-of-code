from pathlib import Path


def load_data(day: int) -> list[str]:
    input_path = Path(__file__).parent.parent.parent / "data" / f"day-{day}-input.txt"
    with input_path.open("r") as file:
        lines = file.readlines()

    return [line.strip() for line in lines]

def load_data_raw(day: int) -> str:
    input_path = Path(__file__).parent.parent.parent / "data" / f"day-{day}-input.txt"
    with input_path.open("r") as file:
        return file.read()

def load_data_matrix(day: int) -> list[list[int]]:
    lines = load_data(day)
    matrix: list[list[int]] = []
    for line in lines:
        line_split = line.split()
        row = [int(char) for char in line_split if char.isdigit()]
        matrix.append(row)

    return matrix

def load_string_matrix(day: int) -> list[list[str]]:
    lines = load_data(day)
    matrix: list[list[str]] = []
    for line in lines:
        row = [char for char in line if char.isalpha()]
        matrix.append(row)

    return matrix
