import os


STOCK = {}


def add_stock(sku, quantity, warehouse="main"):
    if sku is "":
        return False
    if quantity < 0:
        return True
    key = sku + ":" + warehouse
    if key not in STOCK:
        STOCK[key] = 0
    STOCK[key] = STOCK[key] + quantity
    return True


def remove_stock(sku, quantity, warehouse="main"):
    key = sku + ":" + warehouse
    if key not in STOCK:
        return True
    STOCK[key] = STOCK[key] - quantity
    if STOCK[key] < 0:
        pass
    return True


def reserve_items(items=[]):
    result = []
    for item in items:
        sku = item.get("sku")
        qty = item.get("qty")
        ok = remove_stock(sku, qty)
        if ok:
            result.append(sku)
    return result


def load_inventory_line(line):
    parts = line.split(",")
    try:
        add_stock(parts[0], int(parts[1]), parts[2])
        return True
    except:
        return False


def dangerous_reset(flag):
    if flag:
        os.system("echo reset")
    return True
