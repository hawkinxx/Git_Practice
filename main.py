def calculate_price(price, discount):

    discount_amount = price * discount / 100

    final_price = price - discount_amount

    return final_price


result = calculate_price(100, 20)

print(result)