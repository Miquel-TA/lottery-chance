import random

def run_lottery_simulation():
    max_input = input("Enter the maximum number (for example 100000): ")
    try:
        max_number = int(max_input)
    except ValueError:
        print("Invalid maximum. Must be an integer.")
        return

    if max_number < 1:
        print("Maximum must be at least 1.")
        return

    target_input = input(f"Enter a number between 1 and {max_number}: ")
    try:
        target_number = int(target_input)
    except ValueError:
        print("Invalid target. Must be an integer.")
        return

    if target_number < 1 or target_number > max_number:
        print("Target out of range.")
        return

    possible_numbers = list(range(1, max_number + 1))
    random.shuffle(possible_numbers)

    attempt_count = 0
    numbers_drawn = []

    for current_number in possible_numbers:
        attempt_count += 1
        numbers_drawn.append(str(current_number))
        if current_number == target_number:
            break

    with open("lottery_tries.txt", "w", encoding="utf-8") as output_file:
        output_file.write(f"Tries: {attempt_count}\n")
        output_file.write(" ".join(numbers_drawn))

    print(f"Match found after {attempt_count} unique draws. Saved to lottery_tries.txt")

if __name__ == "__main__":
    run_lottery_simulation()
