DEFAULT_RATE = 400
SHIPPING_RATES = {
    "Peshawar": 100,
    "Lahore": 250,
    "Karachi": 300,
}
SAMPLE_CITIES = ("Peshawar", "Lahore", "Karachi", "Quetta")


def shipping_cost(city: str) -> int:
    """Return the shipping cost for a given city, or DEFAULT_RATE if unlisted."""
    return SHIPPING_RATES.get(city, DEFAULT_RATE)


if __name__ == "__main__":
    assert shipping_cost("Peshawar") == 100
    assert shipping_cost("Lahore") == 250
    assert shipping_cost("Karachi") == 300
    assert shipping_cost("Quetta") == 400
    assert shipping_cost("Islamabad") == DEFAULT_RATE
    for city in SAMPLE_CITIES:
        print(f"{city}: {shipping_cost(city)}")
    print("Tests passed: refactored behavior matches legacy code.")
