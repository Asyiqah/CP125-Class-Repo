
def get_rate_per_kg(destination):
    """
    Returns 5.0 for Domestic, 15.0 for International.
    """
    # TODO: Implement this function
    if destination.lower() == "domestic":
        return 5.0
    elif destination.lower() == "international":
        return 15.0

def get_express_charge(is_express):
    """
    Returns 10.0 if is_express is True, otherwise 0.0.
    """
    # TODO: Implement this function
    if is_express == True:
        return 10.0
    else:
        return 0

def calculate_shipping_quote(weight, destination, is_express):
    """
    Calculates final quote: (weight * rate) + express_charge
    """
    # TODO: Implement this function
    rate = get_rate_per_kg(destination)
    express_charge = get_express_charge(is_express)
    final_shipping_quote = (weight * rate) + express_charge
    return final_shipping_quote