def shipping_cost(city):
    if city == "Peshawar":
        return 100
    elif city == "Lahore":
        return 250
    elif city == "Karachi":
        return 300
    else:
        return 400


if __name__ == "__main__":
    print("Peshawar:", shipping_cost("Peshawar"))
    print("Lahore:", shipping_cost("Lahore"))
    print("Karachi:", shipping_cost("Karachi"))
    print("Quetta:", shipping_cost("Quetta"))
