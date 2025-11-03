import os
import csv
import random


""" Exercise 1.1: Temperature Converter """


def temperature():

    while True:

        print('1.Celsius to Fahrenheit\n2.Fahrenheit to Celsius\n3.Celsius to Kelvin\n4.Kelvin to Celsius\n5.Exit')

        choice = input('Choose conversion (1-4): ').strip()

        if choice == 1:
            temperature = int(input("Enter temperature: "))
            f_temperature = (temperature * 9/5) + 32
            print(f"{temperature}C = {f_temperature}F")

        elif choice == 2:
            temperature = int(input("Enter temperature: "))
            c_temperature = (temperature - 32) * 5/9
            print(f"{temperature}F = {c_temperature}C")

        elif choice == 3:
            temperature = int(input("Enter temperature: "))
            k_temperature = temperature + 273.15
            print(f"{temperature}C = {k_temperature}K")

        elif choice == 4:
            temperature = int(input("Enter temperature: "))
            c_temperature = temperature - 273.15
            print(f"{temperature}K = {c_temperature}C")

        elif choice == 5:
            print("Exit Temperature Converter")
            break
        else:
            print("Invalid input, please enter a number between 1,2,3,4,5")


# temperature()


""" Exercise 1.2: List Manipulator """


def list_manipulator(numbers):
    print("This is the min:", min(numbers))
    print("This is the max:", max(numbers))
    print("This is the sum:", sum(numbers))
    print("The average:", sum(numbers) / len(numbers))
    print("This is without duplicates:", set(numbers))
    print("This is sorted ASC:", sorted(numbers))
    print("This is sorted DES:", sorted(numbers, reverse=True))
    print("This is even numbers:", [num for num in numbers if num % 2 == 0])
    print("This is odd numbers:", [num for num in numbers if num % 2 != 0])


# list_of_numbers = [1, 20, 12, 15, 30, 2, 3, 3, 4, 5, 5, 7, 6, 7, 8, 9]
list_of_numbers = [5, 3, 8, 3, 9, 1, 8, 2]

# list_manipulator(list_of_numbers)

""" Exercise 1.3: String Pattern Analyzer """


def str_analyzer(text):
    """ 1.Character frequency count"""
    freq = {}
    for char in text.lower():
        if char not in freq.keys():
            freq[char] = 1
        else:
            freq[char] += 1
    print("Charavter frequency:", freq)
    """ 2.Word count """
    list_of_words = text.split()
    print("Totat words:", len(list_of_words))

    """ 3.Most common character"""
    common_char = []
    for key, val in freq.items():
        if val > 1:
            common_char.append(key)

    """ 4.Is palindrome:"""
    if text[::-1] == text:
        print("This is a palindrome: ", text)
    else:
        print("This is NOT a palindrome: ", text)

    """ 5. Reverse the string """
    print("Reversed: ", text[::-1])


# print(str_analyzer("Python Progpramming"))


""" Exercise 1.4: Number Guessing Game """


def guessing_game():
    attempts = 7
    num_of_guss = 0
    num_value = random.randint(1, 100)

    print("Welcome to number guessing game!")
    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {attempts} attempts to guess it.")
    while True:
        try:
            user_input = int(input("Enter your guss: "))
        except ValueError:
            print("Invalid value")
            user_input = int(input("Enter your guss: "))

        if user_input == num_value:
            num_of_guss += 1
            print(
                f"Congratulations! You guessed it the number is: {num_value}")
            play_again = input("Play again? (yes/no): ").lower()
            if play_again == "no":
                break
            elif play_again == "yes":
                guessing_game()
            else:
                print("Invalid input!")
        elif user_input > num_value:
            attempts -= 1
            num_of_guss += 1
            print(
                f"Too High!\n{attempts} Attempts left\nYour guss: {user_input}")
        elif user_input < num_value:
            attempts -= 1
            num_of_guss += 1
            print(
                f"Too Low!\n{attempts} Attempts left\nYour guss: {user_input}")
        elif attempts == 0:
            print("You lost!")
            play_again = str(input("Play again? (yes/no): ").lower())
            if play_again == "no" or play_again == "n":
                break
            elif play_again == "yes" or play_again == "y":
                guessing_game()
            else:
                print("Invalid input!")


# guessing_game()

""" Exercise 1.5: Shopping Cart System """

the_cart = {
    "Laptop": {"price": 800, "quantity": 1},
    "Mouse": {"price": 25, "quantity": 2}
}


def your_cart(cart):

    while True:
        print("Shopping Cart Menu:\n1. Add item \n2. Remove item \n3. Update quantity\n4. Calculate total price\n5. Apply discount code\n6. Dsplay car summary\n7. Exit")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input!")
            continue
        if choice == 1:
            try:
                item_name = input("Item_name: ").lower().strip()
                price = int(input("Price: "))
                quantity = int(input("Quantity: "))
                cart[item_name] = {"price": price, "quantity": quantity}
            except ValueError:
                print("Invalid input")
                continue
        elif choice == 2:
            try:
                delete_item = input("Enter a product name to delete: ")
            except ValueError:
                print("Invalid input!")
                continue
            del cart[delete_item]
        elif choice == 3:
            try:
                update_item = input(
                    "Enter a product name to update quantity: ")
            except ValueError:
                print("Invalid input")
                continue
            print(
                f"The product {update_item}, The quantity is: {cart[update_item]['quantity']}")

            try:
                new_val = int(input("Enter a new value for the quantity: "))
                cart[update_item]["quantity"] = new_val
            except ValueError:
                print("Invalid input")
                continue
        elif choice == 4:
            total = 0
            for val in cart.values():
                total += (val['price'] * val['quantity'])
            print(f"Your totat price is {total}")
        elif choice == 5:
            for val in cart.values():
                total += (val['price'] * val['quantity'])
            if total > 100:
                total *= 0.9
                print(f"Your totat price after discount is {total}")
            else:
                price(f"You need to speend more than 100 to get the 10% discount.")
        elif choice == 6:
            print("---- Cart Summary ----")
            print("Item        Qty           Price         Total")
            for item, info in cart.items():
                price = info["price"]
                qty = info["quantity"]
                total = price * qty
                print(
                    f"{item}        {qty}           ${price}         ${total}")
        elif choice == 7:
            print("Close")
            break


# your_cart(the_cart)


""" Exercise 1.6: Contact Book Manager """


def contact_book():
    """Create the file if not exist"""
    if not os.path.exists('contact.csv'):
        with open('contact.csv', 'w') as f:
            pass

    while True:
        # data = []
        print("1. Add new contact (name, phone, email)\n2. View all contacts\n3. Search contact by name\n4. Delete contact\n5. Update contact information")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input")
            continue
        if choice == 1:
            try:
                name = input("Name: ")
                phone = input("Phone: ")
                email = input("email: ")
                # data.append([name, phone, email])
            except ValueError:
                print("Invalid input")
                continue
            try:
                with open("contact.csv", 'a', newline="") as f:
                    # f.write(f"{name},{phone},{email}")
                    writer = csv.writer(f)
                    # write a single row for this contact (name, phone, email)
                    writer.writerow([name, phone, email])
                print("Contact added.")
            except IOError:
                print("Error writing to file")
                continue
        if choice == 2:
            try:
                with open("contact.csv", 'r') as f:
                    csv_reader = csv.reader(f)
                    for row in csv_reader:
                        print(row)
            except IOError:
                print("Error with file")
                continue

        if choice == 3:
            try:
                search = input("Enter a new to search: ")
            except ValueError:
                print("Invalid input")
            try:
                with open("contact.csv", 'r') as f:
                    csv_reader = csv.reader(f)
                    for row in csv_reader:
                        if row[0].lower() == search:
                            print("Name: ", row[0])
                            print("Phone: ", row[1])
                            print("Email: ", row[2])
            except IOError:
                print("Error with file")
        if choice == 4:
            try:
                delete = input("Enter a name to delete: ")
            except ValueError:
                print("Invalid input")
            try:
                with open("contact.csv", 'r') as f:
                    csv_reader = csv.reader(f)
                    contacts = list(csv_reader)
                with open("contact.csv", 'w', newline="") as f:
                    writer = csv.writer(f)
                    for row in contacts:
                        if row[0].lower() != delete.lower():
                            writer.writerow(row)
                print("Contact deleted.")

            except IOError:
                print("Error with file")
        if choice == 5:
            try:
                update = input("Enter a name to update: ")
            except ValueError:
                print("Invalid input")
            try:
                with open("contact.csv", 'r') as f:
                    csv_reader = csv.reader(f)
                    contacts = list(csv_reader)
                with open("contact.csv", 'w', newline="") as f:
                    writer = csv.writer(f)
                    for row in contacts:
                        if row[0].lower() == update.lower():
                            print("Current Phone: ", row[1])
                            print("Current Email: ", row[2])
                            new_phone = input("Enter new phone: ")
                            new_email = input("Enter new email: ")
                            writer.writerow([row[0], new_phone, new_email])
                        else:
                            writer.writerow(row)
                print("Contact updated.")

            except IOError:
                print("Error with file")


contact_book()

# with open("contact.csv", 'r') as f:
#     csv_reader = csv.reader(f)
#     contacts = list(csv_reader)
#     for name in contacts:
#         print(name)
#     print(contacts)
