import pathlib
import customers

print("hello customer pleas give us your number")

give = customers.get_name()

print("what do you want? and how many?")

buy = customers.buy()

def calculate_price(price, discount):

    discount_amount = price * discount / 100

    final_price = price - discount_amount

    return final_price


def calculate_tax(price, tax):

    tax_amount = price * tax / 100

    return price + tax_amount

def calculate_shipping(price):

    if price >= 100:
        return 0

    return 10

result = calculate_price(100, 20)

final_result = calculate_tax(result, 10)

print(final_result+ calculate_shipping(final_result))