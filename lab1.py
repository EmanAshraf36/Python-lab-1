

def temp_converter():
    #try and catch -> if input not int
    print("Temperature converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    choice = input("Enter your choice: ")
    from_temp = input("please enter the temperature: ")

    if choice == "1":
        c = float(from_temp)
        f = c * 9 / 5 + 32
        print("The temperature is: ", f)

    elif choice == "2":
        f = float(from_temp)
        c = (f - 32)/1.8
        print("The temperature is: ", c)

    elif choice == "3":
        c = float(from_temp)
        k = c + 273.15
        print("The temperature is: ", k)

    elif choice == "4":
        k = float(from_temp)
        c = k - 273.15
        print("The temperature is: ", c)


def list_manipulator():
    numbers = input("Enter numbers separated by space: ").strip() #string
    str_list = numbers.split(' ')
    original_list = []
    for number in str_list:
        original_list.append(int(number))
    print("Original list: ", original_list)
    print(f"sum: {sum(original_list)}")
    print(f"average: {sum(original_list)/len(original_list)}")
    print(f"max: {max(original_list)}")
    print(f"min: {min(original_list)}")

    no_duplicates = set(original_list)
    print(f"without duplicates: {no_duplicates}")

    print(f"sorted ascending: {sorted(original_list)}")

    even = [x for x in no_duplicates if x % 2 == 0]
    print(f"even numbers: {even}")

    odd = [x for x in no_duplicates if x % 2 == 1]
    print(f"odd numbers: {odd}")

def string_pattern_analyzer():
    text = input("Enter a string pattern: ").strip().lower()
    words = text.split(' ')

    print(f"total characters(with spaces): {len(text)}")

    char_count_without_space = len(text.replace(' ', ''))
    print(f"total characters(without spaces): {char_count_without_space}")

    print(f"total words: {len(words)}")

    dictionary = {}
    for char in text:
        if char in dictionary:
            dictionary[char] += 1
        else:
            dictionary[char] = 1

    print(f"character frequency: {dictionary}")

    print(f"most common character: {max(dictionary, key=dictionary.get)}")

    palindrome = text[::-1]
    if palindrome == text:
        print("Palindrome")
    else:
        print("Not Palindrome")

    print(f"reversed: {palindrome}")

import random
def number_guessing_game():

    print("Welcome to Number guessing game")
    print("I'm thinking of a number between 1 and 100.")
    print("You have 7 attempts")
    attempts = 7
    #number = random.randint(1, 100)
    #number = 55

    while True:
        number = random.randint(1, 100)
        while attempts > 0:
            guess = int(input(f"attempt {8 - attempts} - your guess: "))
            if guess > number:
                print("too high! try again")
                attempts -= 1
            elif guess < number:
                print("too low! try again")
                attempts -= 1
            else:
                print("you win!")
                break

            if attempts == 0:
                print("you lost!")
                break

        play = input("Play again? (y/n): ").lower()
        if play != "y":
            print("bye!")
            break

def shopping_cart_system():

    cart = {}

    def add_item():
        item_name = input("Enter item name: ")
        price = float(input("Enter item price: "))
        quantity = int(input("Enter quantity: "))

        #item = { "item_name" :{"price": price, "quantity": quantity}}
        item = {"price": price, "quantity": quantity, "total": price * quantity}
        cart[item_name] = item #making it the key

        print("Item added!")

    def remove_item():
        item_name = input("Enter item name: ")
        cart.pop(item_name)
        print("Item removed!")

    def update_quantity():
        item_name = input("Enter item name: ")
        new_quantity = int(input("Enter quantity: "))
        cart[item_name]["quantity"] = new_quantity
        cart[item_name]["total"] = new_quantity * cart[item_name]["price"]
        print("Quantity updated!")

    def view_cart():
        print("View cart")
        print("---- cart summary ----")
        print(f"{'Item Name':<10} {'Price':<10} {'Quantity':<10} {'Total':<10} ")
        for key, value in cart.items():
            name = key
            price = value["price"]
            quantity = value["quantity"]
            total_price = value["total"]

            print(f"{name:<10} {price:<10} {quantity:<10} {total_price:<10}")

        print("-" * 30)

        subtotal = sum(value["total"] for value in cart.values())
        print (subtotal)

        discount = 0.1 * subtotal if subtotal > 100 else 0
        print ("Discount: ", discount)

        total = subtotal - discount
        print ("Total: ", total)

    def checkout():
        payment_method = input("please enter the payment method: ")
        if payment_method == "cash":
            print("Cash payment on delivery ...")
        if payment_method == "visa":
            visa_number = input("please enter visa number: ")
            print("processing ... ")
            print("Done!")
        cart.clear()

    choice = 1
    exit_var = 6

    while choice != exit_var:
        print("shopping cart menu")
        print("1. Add item")
        print("2. Remove item")
        print("3. update quantity")
        print("4. view cart")
        print("5. checkout")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_item()
        if choice == 2:
            remove_item()
        if choice == 3:
            update_quantity()
        if choice == 4:
            view_cart()
        if choice == 5:
            checkout()
        # if choice == 6:
        #     print("Thank you for shopping!")
        #     break


######################
# csv file handling
######################
import csv
import os
def contact_book_manager():
    header = ["name", "phone", "email"]
    if not(os.path.exists("contact_book.csv")):
        with open("contact_book.csv", mode="w", newline="") as f:
            writer = csv.writer(f) #creating writer object
            writer.writerow(header)

    def add_new_contact():
        name = input("Enter your name: ")
        phone = input("Enter your phone: ")
        email = input("Enter your email: ")

        with open("contact_book.csv", mode="a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, phone, email])

        print("New contact added!")

    def view_all_contacts():
        with open("contact_book.csv", mode="r", newline="") as f:
            reader = csv.reader(f)
            for i, row in enumerate(reader, start=1):
                print(f"{i}. {row[0]} | {row[1]} | {row[2]}")

    def search_contact(name):
        with open("contact_book.csv", mode="r", newline="") as f:
            reader = csv.reader(f)
            found = False
            for row in reader:
                if row[1] == name.lower():
                    print(f"{row[0]} | {row[2]} | {row[3]}")
                    found = True

    def delete_contact(name):
        with open("contact_book.csv", mode="r", newline="") as f:
            reader = csv.reader(f)
            rows = list(reader)

            header = rows[0]
            remaining_rows = rows[header]
            deleted = False

            for row in rows[1:]:
                if row[0] == name.lower():
                    deleted = True
                else:
                    remaining_rows.append(row)
        with open("contact_book.csv", mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(remaining_rows)

            if deleted:
                print("Contact deleted!")
                # loop over the file and if value not = deleted -> append

    choice, exit_var = 1, 6
    while choice != 6:
        print("Contact book manager")
        print("1. Add new contact")
        print("2. View all contacts")
        print("3. Search contact")
        print("4. Delete contact")
        print("5. update contact")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_new_contact()
        if choice == 2:
            view_all_contacts()
        if choice == 3:
            search_contact(input("Enter contact name: "))
        if choice == 4:
            delete_contact(input("Enter contact name: "))
        #if choice == 5:


def main():
    #temp_converter()
    #list_manipulator()
    #string_pattern_analyzer()
    #number_guessing_game()
    #shopping_cart_system()
    contact_book_manager()
if __name__ == '__main__':
    main()