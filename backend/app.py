from flask import Flask, render_template, request, jsonify
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask_cors import CORS

from algorithms.beam_search import beam_search
from algorithms.weather_sort import weather_sort
from algorithms.score import score





from data.data import binary_matrix, quality, cities_by_month

app = Flask(__name__)
CORS(app)
@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')
@app.route('/tracks.html')
def tracks():
    return render_template('tracks.html')
@app.route('/optimize', methods=['POST'])
def optimize():
    data = request.get_json()

    alpha = float(data.get("alpha", 0.5))
    beta = float(data.get("beta", 0.5))
    beam_width = int(data.get("beam_width", 10))
    print(f"Получены параметры: alpha={alpha}, beta={beta}, beam_width={beam_width}")  # Для отладки


    from data.data import cities_by_month
    for month in cities_by_month:
        cities_by_month[month] = []

    # сортировка городов
    cities_by_month = weather_sort(binary_matrix, quality)

    # поиск лучшего маршрута
    best_routes = beam_search(cities_by_month, alpha, beta, beam_width)

    best_route = best_routes[0]
    route_score = score(best_route, alpha, beta)
    print("BEST ROUTE:", best_route)
    return jsonify({
        "best_route": best_route,
        "total_time": route_score["total_time"],
        "total_cost": route_score["total_cost"],
        "transitions": route_score["transitions"]
    })
if __name__ == '__main__':
    app.run(debug=True)