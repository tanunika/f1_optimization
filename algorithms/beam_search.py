from itertools import permutations
from typing import final

from algorithms.score import score

def beam_search(cities_by_month, alpha, beta, beam_width):
    month_order = ["Март", "Апрель", "Май", "Июнь", "Июль", "Август",
                   "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
    routes = [[]]

    for month in month_order:
        items = cities_by_month.get(month, [])
        if not items:
            continue
        new_routes = []

        # перестановки городов внутри месяца
        perms = list(permutations(items))

        for route in routes:
            for perm in perms:
                new_route = route + list(perm)

                result = score(new_route, alpha, beta)

                score_value = alpha * result["total_time"] + beta * result["total_cost"]
                new_routes.append({
                    "route": new_route,
                    "score": score_value
                })
        k = min(beam_width, len(new_routes))
        new_routes.sort(key=lambda r: r["score"])
        routes = [item["route"] for item in new_routes[:k]]

    final_route = []
    for route in routes:
        flat = []
        for block in route:
            flat += block
        final_route.append(flat)
    return routes


