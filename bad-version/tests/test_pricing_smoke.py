from shoppulse.pricing import format_currency


def test_format_currency_smoke():
    assert format_currency(10.126) == "$10.13"
