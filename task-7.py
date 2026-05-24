import random

def generate_dice_sum():
    first = random.randint(1, 6)
    second = random.randint(1, 6)
    return first + second

def monte_carlo_simulation(num_points):
    dice_sums = { i:0 for i in range(2, 13) }
    for _ in range(num_points):
        dice_sum = generate_dice_sum()
        dice_sums[dice_sum] += 1

    probabilities = { dice_sum: (count / num_points) * 100 for dice_sum, count in dice_sums.items() }

    return probabilities


if __name__ == '__main__':
    num_points = 1_500_000

    expected_probability = {
        2: 2.78,
        3: 5.56,
        4: 8.33,
        5: 11.11,
        6: 13.89,
        7: 16.67,
        8: 13.89,
        9: 11.11,
        10: 8.33,
        11: 5.56,
        12: 2.78
    }

    actual_probabilities = monte_carlo_simulation(num_points)
    print("| Dice Sum | Expected Probability (%) | Actual Probability (%) | Diff (%) |")
    print("-"*75)
    for dice_sum in range(2, 13):
        expected = expected_probability[dice_sum]
        actual = actual_probabilities[dice_sum]
        print(f"| {dice_sum:8} | {expected:24.2f} | {actual:22.3f} | {abs(expected - actual):8.3f} |")


