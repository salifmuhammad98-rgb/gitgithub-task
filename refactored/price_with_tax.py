TAX_RATE = 0.17


def calculate_price_with_tax(
    unit_price: float,
    quantity: int,
    tax_rate: float = TAX_RATE,
) -> float:
    """Calculate the total price of items including tax."""
    subtotal = unit_price * quantity
    tax_amount = subtotal * tax_rate
    return subtotal + tax_amount


if __name__ == "__main__":
    assert calculate_price_with_tax(100, 2) == 234.0
    assert calculate_price_with_tax(0, 5) == 0.0
    assert calculate_price_with_tax(50, 1) == 58.5
    print(
        calculate_price_with_tax(100, 2),
        calculate_price_with_tax(0, 5),
        calculate_price_with_tax(50, 1),
    )
    print("Tests passed: refactored behavior matches legacy code.")
