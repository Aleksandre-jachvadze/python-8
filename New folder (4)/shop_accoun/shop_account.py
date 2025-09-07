class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)

    def __str__(self):
        return f"Name: {self.name}, Price: ${self.price:.2f}, Quantity: {self.quantity}"


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, name, price, quantity):
        for product in self.products:
            if product.name == name:
                product.quantity += int(quantity)
                print(f"Updated quantity of {name}.")
                return
        self.products.append(Product(name, price, quantity))
        print("Product added successfully!")

    def remove_product(self, name):
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                print("Product removed successfully!")
                return
        print("Product not found.")

    def update_quantity(self, name, quantity):
        if int(quantity) < 0:
            print("Quantity cannot be negative.")
            return
        for product in self.products:
            if product.name == name:
                product.quantity = int(quantity)
                print("Product quantity updated successfully!")
                return
        print("Product not found.")

    def display_products(self):
        if not self.products:
            print("No products in inventory.")
            return
        print("\nCurrent Inventory:\n")
        for idx, product in enumerate(self.products, start=1):
            print(f"{idx}. {product}")


# Main program loop
if __name__ == "__main__":
    inventory = Inventory()

    while True:
        print("\nWelcome to the Inventory Management System!\n")
        print("1. Add a new product")
        print("2. Remove a product")
        print("3. Update product quantity")
        print("4. Display all products")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == '1':
            name = input("Enter product name: ")
            price = input("Enter product price: ")
            quantity = input("Enter product quantity: ")
            inventory.add_product(name, price, quantity)

        elif choice == '2':
            name = input("Enter product name to remove: ")
            inventory.remove_product(name)

        elif choice == '3':
            name = input("Enter product name to update: ")
            quantity = input("Enter new quantity: ")
            inventory.update_quantity(name, quantity)

        elif choice == '4':
            inventory.display_products()

        elif choice == '5':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")
