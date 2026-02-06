import numpy as np
from sklearn.linear_model import LinearRegression

def predict_empty_time(current_stock):
    # simulated historical sales
    hours = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
    sales = np.array([2, 4, 6, 8, 10])

    model = LinearRegression()
    model.fit(hours, sales)

    rate = model.coef_[0]

    if rate == 0:
        return "Unknown"

    time_to_empty = current_stock / rate

    return f"{round(time_to_empty,1)} hours"
