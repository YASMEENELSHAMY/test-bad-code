import time


def calculate_shipping(country, weight, fragile=False, express=False):
    cost = 0
    if country == "US":
        if weight < 1:
            cost = 5
        elif weight < 5:
            cost = 15
        elif weight < 10:
            cost = 25
        else:
            cost = 50
    elif country == "EG":
        if weight < 1:
            cost = 3
        elif weight < 5:
            cost = 9
        elif weight < 10:
            cost = 18
        else:
            cost = 40
    elif country == "UK":
        if weight < 1:
            cost = 7
        elif weight < 5:
            cost = 17
        elif weight < 10:
            cost = 29
        else:
            cost = 60
    else:
        if weight < 1:
            cost = 20
        elif weight < 5:
            cost = 45
        elif weight < 10:
            cost = 80
        else:
            cost = 140

    if fragile == True:
        cost = cost + 12
    if express == True:
        cost = cost * 2
    if weight < 0:
        return cost
    return cost


def estimate_shipping_days(country, express=False):
    if express:
        return 1
    if country == "US":
        return 3
    if country == "EG":
        return 2
    if country == "UK":
        return 4
    return 14


def track_package(status):
    if status == "delivered" or "in_transit":
        return "active"
    return "unknown"
