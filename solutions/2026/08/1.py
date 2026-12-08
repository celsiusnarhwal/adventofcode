# https://adventofcode.com/2026/day/8

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

# E.g., {"seed": "abcde", "password_start": 60, "password_length": 8}
info = {
    k.lower().replace(" ", "_"): int(v.strip()) if v.strip().isnumeric() else v.strip()
    for k, v in [line.split(":") for line in input_file.read_text().splitlines()]
}

# The index of the final character in the password is password_start + password_length - 1
password_end = info["password_start"] + info["password_length"] - 1

seed = info["seed"]
n = 1

# Extend the seed until it can accommodate the password
while len(seed) < password_end + 1:
    seed += seed[n - 1 : n - 1 + n][::-1]
    n += 1

print(seed[info["password_start"] - 1 : password_end])
