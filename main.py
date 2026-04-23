# main.py
from data.data import *
from algorithms.weather_sort import weather_sort
from algorithms.beam_search import beam_search

# Параметры
alpha = 0.6
BETA = 0.4
BEAM_WIDTH = 15

# Шаг 1: Сортировка городов
cities_by_month = weather_sort(binary_matrix, quality)

# Шаг 2: Beam Search
best_routes = beam_search(cities_by_month, alpha, BETA, BEAM_WIDTH)

# Шаг 3: Вывод результатов
print("\n" + "="*60)
print("ЛУЧШИЕ МАРШРУТЫ")
print("="*60)

for i, route in enumerate(best_routes[:5]):
    print(f"{i+1}. {' → '.join(route)}")