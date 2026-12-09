# https://adventofcode.com/2026/day/8

from pathlib import Path

import sympy as sp
from algorithms.searching import binary_search_first_true

input_file = Path(__file__).parent / "input.txt"

# E.g., {"seed": "abcde", "password_start": 60, "password_length": 8}
info = {
    k.lower().replace(" ", "_"): int(v.strip()) if v.strip().isnumeric() else v.strip()
    for k, v in [line.split(":") for line in input_file.read_text().splitlines()]
}


def additions_after_step(step: int) -> int:
    """
    Return the number of derived characters in the password at the given step.
    """
    n = sp.symbols("n")
    return sp.summation(n, (n, 1, n - 1)).subs({n: step + 1})


def positions_in_step(step: int) -> list[int]:
    """
    Return the list of 1-indexed positions added by the given step.
    """
    step -= 1
    return list(range(get_length_at_step(step) + 1, get_length_at_step(step + 1) + 1))


def get_length_at_step(step: int) -> int:
    """
    Return the length of the string at the given step.
    """
    return len(info["seed"]) + additions_after_step(step)


def get_steps_for_length(length: int) -> int:
    """
    Return the number of steps required to create a string of at least the given length.
    """
    return binary_search_first_true(
        0, length, lambda step: len(info["seed"]) + additions_after_step(step) >= length
    )


info["password_start"] += 100000000000000

# Get the 1-indexed position of each character in the password
password_positions = list(
    range(info["password_start"], info["password_start"] + info["password_length"])
)

total_steps = get_steps_for_length(password_positions[-1])
password = ""

# For every 1-indexed position...
for position in password_positions:
    # While the position is outside the seed...
    while position > len(info["seed"]):
        # Get the step that added the position
        position_step = get_steps_for_length(position)

        # Every step N copies the characters from 1-indexed position N to position 2N - 1 and appends them reversed.
        # If a particular character is located at the 0-indexed offset k in the block appended by step N,
        # that character was copied from 1-indexed position 2N - 1 - k.
        position = (
            (2 * position_step) - 1 - positions_in_step(position_step).index(position)
        )

    # Get the password character from the seed
    password += info["seed"][position - 1]

assert password == "pfvdqgbcpfvdqqfb"
print(password)
