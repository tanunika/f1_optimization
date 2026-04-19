import numpy as np
from numpy.ma.core import maximum

from data.data import *

def weather_sort(binary_matrix, quality):

    result = {
        key: [x * y for x, y in zip(binary_matrix[key], quality[key])]
        for key in binary_matrix
    }
    months = ["Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь ", "Октябрь ", "Ноябрь ", "Декабрь "]
    for key, value in result.items():
        if value:
            maximum = max(value)
            max_index = value.index(maximum)
            best_months = months[max_index]
            cities_by_month[best_months].append(key)
    return cities_by_month

if __name__ == "__main__":
    result = weather_sort(binary_matrix, quality)
    print(result)



