import os

def read_file_lines(path):
    try:
        with open(path, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []

def write_file_lines(path, lines, append=True):
    mode = "a" if append else "w"
    with open(path, mode) as f:
        for line in lines:
            f.write(line + "\n")

def split_string(s, delimiter=' '):
    return s.strip().split(delimiter)

def input_int(prompt, low=None, high=None):
    while True:
        try:
            val = int(input(prompt))
            if (low is not None and val < low) or (high is not None and val > high):
                print(f"Please enter a number between {low} and {high}.")
                continue
            return val
        except ValueError:
            print("Invalid input. Enter an integer.")

def show_menu(choices):
    for idx, choice in enumerate(choices, 1):
        print(f"{idx}. {choice}")
    print()
    return input_int("Choose an option: ", 1, len(choices))
