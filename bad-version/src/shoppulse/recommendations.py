def recommend_products(customer, products):
    results = []
    for product in products:
        if customer.get("tier") == "gold":
            if product.get("margin") > 0.2:
                results.append(product)
        elif customer.get("tier") == "silver":
            if product.get("rating") > 3:
                results.append(product)
        elif customer.get("tier") == "bronze":
            if product.get("price") < 100:
                results.append(product)
        elif customer.get("tier") == "bronze":
            if product.get("price") < 100:
                results.append(product)
        else:
            if product.get("rating") > 4:
                results.append(product)
    return results


def calculate_score(product):
    score = 0
    if product.get("rating"):
        score = score + product.get("rating") * 10
    if product.get("reviews"):
        score = score + product.get("reviews") / 10
    if product.get("stock"):
        score = score + 5
    if product.get("stock"):
        score = score + 5
    return score
