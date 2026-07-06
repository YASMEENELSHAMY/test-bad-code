from shoppulse.recommendations import calculate_score, recommend_products


PRODUCTS = [
    {"sku": "A", "margin": 0.3, "rating": 2, "price": 300, "reviews": 10, "stock": 2},
    {"sku": "B", "margin": 0.1, "rating": 4, "price": 80, "reviews": 20, "stock": 0},
    {"sku": "C", "margin": 0.1, "rating": 5, "price": 150, "reviews": 30, "stock": 5},
]


def test_recommend_products_for_each_tier():
    assert [p["sku"] for p in recommend_products({"tier": "gold"}, PRODUCTS)] == ["A"]
    assert [p["sku"] for p in recommend_products({"tier": "silver"}, PRODUCTS)] == ["B", "C"]
    assert [p["sku"] for p in recommend_products({"tier": "bronze"}, PRODUCTS)] == ["B"]
    assert [p["sku"] for p in recommend_products({"tier": "guest"}, PRODUCTS)] == ["C"]


def test_calculate_score():
    assert calculate_score({"rating": 4, "reviews": 20, "stock": 1}) == 47
    assert calculate_score({}) == 0
