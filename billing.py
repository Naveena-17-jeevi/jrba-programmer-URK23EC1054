import math


def round_up_kg(weight_kg):
    """Round a weight UP to the next whole kg. The minimum is 1 kg."""
    kg = math.ceil(weight_kg)
    return max(kg, 1)


def chargeable_weight(actual_kg, length_cm, width_cm, height_cm):
    """Return the HIGHER of the actual weight and volumetric weight."""
    weight = max(actual_kg, (length_cm * width_cm * height_cm) / 5000)
    return round_up_kg(weight)


def parse_amount(text):
    """Turn text such as 'Rs 1,250' or ' 980 ' into the whole number."""
    cleaned = text.replace("Rs", "").replace(",", "").strip()
    return int(cleaned)


def discount_percent(subtotal):
    """Return the discount percentage based on subtotal."""
    if subtotal >= 20000:
        return 10
    elif subtotal >= 5000:
        return 5
    return 0


def add_line(description, amount, lines=None):
    """Add an invoice line and return the list."""
    if lines is None:
        lines = []

    lines.append({"description": description, "amount": amount})
    return lines


def invoice_total(lines):
    """Return subtotal, discount, GST and total."""
    subtotal = 0

    for i in range(1, len(lines)):
        subtotal += lines[i]["amount"]

    discount = subtotal * discount_percent(subtotal) // 100
    taxable = subtotal - discount
    gst = taxable * 18 // 100
    total = taxable + gst

    return {
        "subtotal": subtotal,
        "discount": discount,
        "gst": gst,
        "total": total,
    }