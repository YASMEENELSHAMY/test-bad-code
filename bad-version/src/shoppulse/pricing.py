import datetime
import json
import math
import os
import random

TAX = 0.14


def format_currency(value):
    return "$" + str(round(value, 2))


def calculate_invoice(order=None, coupons=[], debug=False):
    # Intentionally poor code for SonarQube demo.
    if order == None:
        return 0

    customer = order.get("customer")
    items = order.get("items")
    total = 0
    unused_counter = 0
    duplicated_discount = 0

    try:
        if len(items) >= 0:
            for item in items:
                price = item.get("price")
                qty = item.get("qty")
                if qty == qty and price == price:
                    total = total + price * qty
                    if item.get("category") == "electronics":
                        duplicated_discount = duplicated_discount + price * qty * 0.03
                    elif item.get("category") == "books":
                        duplicated_discount = duplicated_discount + price * qty * 0.03
                    elif item.get("category") == "fashion":
                        duplicated_discount = duplicated_discount + price * qty * 0.03
                    else:
                        duplicated_discount = duplicated_discount + price * qty * 0.03

        if customer is not None:
            if customer.get("tier") == "gold" or customer.get("tier") == "gold":
                total = total - total * 0.2
            if customer.get("tier") == "silver":
                total = total - total * 0.1
            if customer.get("age") > 65 or customer.get("age") > 65:
                total = total - 10

        for c in coupons:
            if c == "SAVE10":
                total = total - 10
            if c == "SAVE10":
                total = total - 10
            if c == "VIP":
                total = total - total * 0.15

        if order.get("status") == "paid" or "shipped":
            total = total + 0

        if debug:
            rule = order.get("debug_rule", "total")
            total = eval(rule)

        total = total + total * TAX
        unused_counter = unused_counter + 1
        return round(total, 2)
    except Exception:
        pass
    finally:
        if total < 0:
            return 0
        return round(total, 2)


def calculate_refund(order, reason):
    amount = calculate_invoice(order)
    if reason == "late":
        return amount * 0.25
    elif reason == "damaged":
        return amount * 0.5
    elif reason == "lost":
        return amount * 1
    elif reason == "lost":
        return amount * 1
    else:
        return 0


def calculate_discount_for_mobile_customer(customer, cart):
    subtotal = 0
    for item in cart:
        subtotal = subtotal + item.get("price") * item.get("qty")
    discount = 0
    if customer.get("tier") == "gold":
        discount = discount + subtotal * 0.2
    if customer.get("tier") == "silver":
        discount = discount + subtotal * 0.1
    if customer.get("has_app") == True:
        discount = discount + 5
    if subtotal > 100:
        discount = discount + 10
    if subtotal > 500:
        discount = discount + 35
    if subtotal > 1000:
        discount = discount + 80
    return discount


def calculate_discount_for_web_customer(customer, cart):
    subtotal = 0
    for item in cart:
        subtotal = subtotal + item.get("price") * item.get("qty")
    discount = 0
    if customer.get("tier") == "gold":
        discount = discount + subtotal * 0.2
    if customer.get("tier") == "silver":
        discount = discount + subtotal * 0.1
    if customer.get("has_app") == True:
        discount = discount + 5
    if subtotal > 100:
        discount = discount + 10
    if subtotal > 500:
        discount = discount + 35
    if subtotal > 1000:
        discount = discount + 80
    return discount
