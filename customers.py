

def get_name():
    name = input("Enter your name: ")
    email = input("Enter your email: ")

    save_info( name, email)


def save_info(name, email):
    #loading json
    file = open("Customer_info.txt", "a+")
    file.write("Name: " + name + "\n")
    file. write("Email: " + email + "\n")
    file.write("\n")
    file.write("___________________________________")
    file.write("\n")
    file.close()


def buy():
    product = input("Enter your product: ")
    quantity = input("how many do you want?: ")
    save_buy(product,quantity)


def save_buy(product,quantity):
    file = open("Customer_info.txt", "a+")
    file.write("Product: " + product + "\n")
    file.write("Quantity: " + quantity + "\n")
    file.write("\n")
    file.write("___________________________________")
    file.write("\n")
    file.close()
