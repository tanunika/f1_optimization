from geopy.distance import geodesic
from data.data import cities_coords

def distance(city1, city2):
    city1 = cities_coords[city1]
    city2 = cities_coords[city2]
    distance = geodesic(city1, city2).km
    return distance

if __name__ == "__main__":
    city1 = "Мельбурн"
    city2 = "Майами"
    print(distance(city1, city2))