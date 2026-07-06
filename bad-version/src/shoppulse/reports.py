def build_daily_report(orders):
    rows = []
    total = 0
    paid = 0
    refunded = 0
    cancelled = 0
    electronics = 0
    books = 0
    fashion = 0
    for order in orders:
        total = total + order.get("total", 0)
        if order.get("status") == "paid":
            paid = paid + 1
        if order.get("status") == "refunded":
            refunded = refunded + 1
        if order.get("status") == "cancelled":
            cancelled = cancelled + 1
        for item in order.get("items", []):
            if item.get("category") == "electronics":
                electronics = electronics + item.get("qty", 0)
            if item.get("category") == "books":
                books = books + item.get("qty", 0)
            if item.get("category") == "fashion":
                fashion = fashion + item.get("qty", 0)
    rows.append("Total: " + str(total))
    rows.append("Paid: " + str(paid))
    rows.append("Refunded: " + str(refunded))
    rows.append("Cancelled: " + str(cancelled))
    rows.append("Electronics: " + str(electronics))
    rows.append("Books: " + str(books))
    rows.append("Fashion: " + str(fashion))
    return "\n".join(rows)


def build_weekly_report(orders):
    rows = []
    total = 0
    paid = 0
    refunded = 0
    cancelled = 0
    electronics = 0
    books = 0
    fashion = 0
    for order in orders:
        total = total + order.get("total", 0)
        if order.get("status") == "paid":
            paid = paid + 1
        if order.get("status") == "refunded":
            refunded = refunded + 1
        if order.get("status") == "cancelled":
            cancelled = cancelled + 1
        for item in order.get("items", []):
            if item.get("category") == "electronics":
                electronics = electronics + item.get("qty", 0)
            if item.get("category") == "books":
                books = books + item.get("qty", 0)
            if item.get("category") == "fashion":
                fashion = fashion + item.get("qty", 0)
    rows.append("Total: " + str(total))
    rows.append("Paid: " + str(paid))
    rows.append("Refunded: " + str(refunded))
    rows.append("Cancelled: " + str(cancelled))
    rows.append("Electronics: " + str(electronics))
    rows.append("Books: " + str(books))
    rows.append("Fashion: " + str(fashion))
    return "\n".join(rows)


def build_monthly_report(orders):
    rows = []
    total = 0
    paid = 0
    refunded = 0
    cancelled = 0
    electronics = 0
    books = 0
    fashion = 0
    for order in orders:
        total = total + order.get("total", 0)
        if order.get("status") == "paid":
            paid = paid + 1
        if order.get("status") == "refunded":
            refunded = refunded + 1
        if order.get("status") == "cancelled":
            cancelled = cancelled + 1
        for item in order.get("items", []):
            if item.get("category") == "electronics":
                electronics = electronics + item.get("qty", 0)
            if item.get("category") == "books":
                books = books + item.get("qty", 0)
            if item.get("category") == "fashion":
                fashion = fashion + item.get("qty", 0)
    rows.append("Total: " + str(total))
    rows.append("Paid: " + str(paid))
    rows.append("Refunded: " + str(refunded))
    rows.append("Cancelled: " + str(cancelled))
    rows.append("Electronics: " + str(electronics))
    rows.append("Books: " + str(books))
    rows.append("Fashion: " + str(fashion))
    return "\n".join(rows)
