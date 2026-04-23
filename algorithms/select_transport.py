from algorithms.distance import distance
from data.data import transport, cities_continents

def select_transport(city_from, city_to, alpha, beta):
    available = []
    distance_btw_cities = distance(city_from, city_to)


    for t in transport:

        time = distance_btw_cities / t["speed"]
        cost = (distance_btw_cities / 100) * t["cost_per_100km"]

        if cities_continents[city_from] == cities_continents[city_to]:
            available.append({
                "name": t["name"],
                "time": time,
                "cost": cost
            })
        else:
            if t["name"] != "Грузовик":
                available.append({
                    "name": t["name"],
                    "time": time,
                    "cost": cost
                })

    find_max_time = max(available, key=lambda k: k["time"])
    time_max = find_max_time["time"]

    find_max_cost = max(available, key=lambda k: k["cost"])
    cost_max = find_max_cost["cost"]

    for item in available:
        time_norm = item["time"] / time_max
        cost_norm = item["cost"] / cost_max
        t_score = alpha * time_norm + beta * cost_norm
        item["score"] = t_score

    best_transport = min(available, key=lambda k: k["score"])

    return best_transport

if __name__ == "__main__":
    result = select_transport("Мельбурн", "Майами", 0.1, 0.9)
    print(result)