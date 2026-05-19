from typing import Dict, Tuple, Callable

items = {
  "pizza": {"cost": 50, "calories": 300}, # 6.0
  "hamburger": {"cost": 40, "calories": 250}, # 6.25
  "hot-dog": {"cost": 30, "calories": 200}, # 6.7
  "pepsi": {"cost": 10, "calories": 100}, # 10
  "cola": {"cost": 15, "calories": 220}, # 14.7
  "potato": {"cost": 25, "calories": 350} # 14
}


def greedy_algorithm(items: Dict[str, Dict[str, int]], budget: int) -> Tuple[list[str], int, int]:
    items_sorted = sorted(items.items(), key=lambda item: item[1]["calories"] / item[1]["cost"], reverse=True)

    current_price = 0
    current_calories = 0
    ordered_items = []

    for name, metadata in items_sorted:
        cost, calories = metadata["cost"], metadata["calories"]
        if current_price + cost <= budget:
            current_price += cost
            current_calories += calories
            ordered_items.append(name)

    return ordered_items, current_price, current_calories


def dynamic_programming(items: Dict[str, Dict[str, int]], budget: int) -> Tuple[list[str], int, int]:
    item_names = list(items.keys())
    n = len(items)
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(budget + 1):
            cost = items[item_names[i - 1]]["cost"]
            calories = items[item_names[i - 1]]["calories"]
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - cost] + calories)
            else:
                dp[i][w] = dp[i - 1][w]


    w = budget
    ordered_items = []
    print(item_names)
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            ordered_items.append(item_names[i - 1])
            w -= items[item_names[i - 1]]["cost"]

    total_price = sum(items[name]["cost"] for name in ordered_items)
    total_calories = sum(items[name]["calories"] for name in ordered_items)

    return ordered_items[::-1], total_price, total_calories


def print_results(
    algorythm: Callable[[Dict[str, Dict[str, int]], int], Tuple[list[str], int, int]],
    items: Dict[str, Dict[str, int]],
    budget: int
):
    ordered_items, price, calories = algorythm(items, budget)
    print(f"Ordered items: {ordered_items}")
    print(f"Total price: {price}")
    print(f"Total calories: {calories}")


if __name__ == '__main__':
    # Case when greedy finds not the best solution
    # Budget == 100
    # 15 + 25 + 10 + 30 = 80 (220 + 350 + 100 + 200 = 870)
    # 25 + 15 + 10 + 50 = 100 (350 + 220 + 100 + 300 = 970
    print("Items")
    for name, metadata in items.items():
        print(f"{name}: cost = {metadata['cost']}, calories = {metadata['calories']}")
    print()
    budget = 100

    print(f"Greedy algorithm results (for budget = {budget}):")
    print_results(greedy_algorithm, items, budget)
    print()
    print(f"Dynamic algorithm results (for budget = {budget}):")
    print_results(dynamic_programming, items, budget)
