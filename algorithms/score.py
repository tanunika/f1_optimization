from itertools import permutations
from algorithms.select_transport import select_transport  # импортируем функцию

def score(route ,alpha, beta):

    total_time = 0
    total_cost = 0
    transitions = []

    for i in range(len(route) - 1):
        city_from, city_to = route[i], route[i + 1]
        best = select_transport(city_from, city_to, alpha, beta)

        total_time += best["time"]
        total_cost += best["cost"]
        transitions.append({
            "from": city_from,
            "to": city_to,
            "time": best["time"],
            "cost": best["cost"]
        })

    return {
        "total_time": total_time,
        "total_cost": total_cost,
        "transitions": transitions
    }
if __name__ == "__main__":
    cities = ["Мельбурн", "Сахир", "Майами"]
    alpha = 0.5
    beta = 0.5

    print("Все маршруты:\n")

    for route in permutations(cities):
        result = score(route, alpha, beta)

        print(f"Маршрут: {route}")
        print(f"  Общее время: {result['total_time']}")
        print(f"  Общая стоимость: {result['total_cost']}")
        print("  Переходы:")
        for t in result["transitions"]:
            print(f"    {t['from']} → {t['to']}: {t['time']}ч, {t['cost']}₽")
        print()