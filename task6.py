cash=80
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}
def greedy_algorithm(cash, items):
    taken_greedy=[]
    sorted_items = sorted(
        items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True
    )
    
    for name, data in sorted_items:
        if cash >= data["cost"]:
            taken_greedy.append(name)
            cash -= data["cost"]
    return cash, taken_greedy


def dynamic_programming (items, cash):
    taken_dynamic=[]
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    calories = [items[n]["calories"] for n in names]

    dp = [0] * (cash + 1)
    choice = [[False] * (cash + 1) for _ in range(len(names))]

    for i in range(len(names)):
        for m in range(cash, costs[i] - 1, -1):
            if dp[m - costs[i]] + calories[i] > dp[m]:
                dp[m] = dp[m - costs[i]] + calories[i]
                choice[i][m] = True

    m = cash

    for i in range(len(names) - 1, -1, -1):
        if choice[i][m]:
            taken_dynamic.append(names[i])
            m -= costs[i]

    taken_dynamic.reverse()
    return taken_dynamic, m, dp[cash]


cash_left, taken_greedy=greedy_algorithm(cash, items)
taken_dynamic, remaining_cash, max_calories = dynamic_programming(items, cash)
print("result using greedy algorithm:", taken_greedy)
print( "money left, using greedy algorithm:", cash_left)
print("result using dynamic programming:",taken_dynamic)
print("Money left, using dynamic programming:", remaining_cash)
print("result max calories, using dynamic programming:", max_calories)
