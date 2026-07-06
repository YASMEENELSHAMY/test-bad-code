def recommend_products(customer: dict, products: list[dict]) -> list[dict]:
    tier = customer.get("tier", "bronze")
    return [product for product in products if _matches_tier_strategy(tier, product)]


def _matches_tier_strategy(tier: str, product: dict) -> bool:
    strategies = {
        "gold": lambda product: product.get("margin", 0) > 0.2,
        "silver": lambda product: product.get("rating", 0) > 3,
        "bronze": lambda product: product.get("price", 0) < 100,
    }
    return strategies.get(tier, lambda product: product.get("rating", 0) > 4)(product)


def calculate_score(product: dict) -> float:
    rating_score = product.get("rating", 0) * 10
    review_score = product.get("reviews", 0) / 10
    stock_bonus = 5 if product.get("stock", 0) > 0 else 0
    return rating_score + review_score + stock_bonus
