def calculate_price(price, discount):

    discount_amount = price * discount / 100

    final_price = price - discount_amount

    return final_price


def calculate_tax(price, tax):

    tax_amount = price * tax / 100

    return price + tax_amount


result = calculate_price(100, 20)

final_result = calculate_tax(result, 10)

print(final_result)