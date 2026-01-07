from tabulate import tabulate

# ========= The beginning of the class ==========
class Shoe:
    """A class representing a shoe item in the inventory."""

    def __init__(self, country, code, product, cost, quantity):
        """
        Initialize the Shoe object.

        Args:
            country (str): Country where the shoe is sold.
            code (str): Unique product code.
            product (str): Product name.
            cost (float): Price of the shoe.
            quantity (int): Quantity in stock.
        """
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)

    def get_cost(self):
        """Return the cost of the shoe."""
        return self.cost

    def get_quantity(self):
        """Return the quantity of the shoe."""
        return self.quantity

    def __str__(self):
        """Return a string representation of the Shoe object."""
        return f"{self.country},{self.code},{self.product},{self.cost},{self.quantity}"


# ============= Shoe list ============
shoe_list = []
"""A global list used to store Shoe objects."""


# ========== Functions outside the class ==========
def read_shoes_data():
    """Read shoe data from inventory.txt and populate the shoe_list."""
    shoe_list.clear()  # Prevent duplicates
    try:
        with open("inventory.txt", "r") as file:
            next(file)  # Skip the header
            for line in file:
                line = line.strip()
                try:
                    country, code, product, cost, quantity = line.split(",")
                    shoe = Shoe(country, code, product, float(cost), int(quantity))
                    shoe_list.append(shoe)
                except ValueError:
                    print(f"Error processing line: {line}")
        print("Shoe data loaded successfully.")
    except FileNotFoundError:
        print("Error: 'inventory.txt' not found. "
              "Please ensure it is in the same directory.")
    return shoe_list


def capture_shoes():
    """Capture user input to create and store a new Shoe object."""
    country = input("Enter the country: ")
    code = input("Enter the code: ")
    product = input("Enter the product: ")

    try:
        cost = float(input("Enter the cost: "))
        quantity = int(input("Enter the quantity: "))
    except ValueError:
        print("Cost and quantity must be numeric values!")
        return None

    shoe = Shoe(country, code, product, cost, quantity)
    shoe_list.append(shoe)
    update_inventory_file()  # ✅ Save new shoe to file immediately
    print("New shoe captured and saved successfully.")
    return shoe


def view_all():
    """Display all shoes in a tabulated format."""
    if not shoe_list:
        print("No shoes in the list. Please load or add data first.")
        return

    header = ["Country", "Code", "Product", "Cost", "Quantity"]
    table = [[s.country, s.code, s.product, s.cost, s.quantity]
             for s in shoe_list]
    print(tabulate(table, headers=header, tablefmt="grid"))


def re_stock():
    """Find and restock the shoe with the lowest quantity."""
    if not shoe_list:
        print("No shoes to restock.")
        return

    lowest_shoe = min(shoe_list, key=lambda s: s.quantity)
    print(f"Lowest stock: {lowest_shoe.product} ({lowest_shoe.quantity})")

    restock = input("Do you want to restock this item? (yes/no): ").lower()
    if restock == "yes":
        try:
            add_quantity = int(input("Enter quantity to add: "))
            lowest_shoe.quantity += add_quantity
            print(f"Updated {lowest_shoe.product}: {lowest_shoe.quantity}")
            update_inventory_file()
        except ValueError:
            print("Invalid quantity entered.")


def search_shoe():
    """Search for a shoe by its code and display it."""
    code = input("Enter shoe code to search: ")
    for shoe in shoe_list:
        if shoe.code == code:
            print(f"\nFound: {shoe}")
            return shoe
    print("Shoe not found.")
    return None


def value_per_item():
    """Calculate and display the total value for each shoe item."""
    if not shoe_list:
        print("No shoes in the list.")
        return

    for shoe in shoe_list:
        value = shoe.cost * shoe.quantity
        print(f"Total value for {shoe.product}: R{value:.2f}")


def highest_qty():
    """Display the shoe with the highest quantity in stock."""
    if not shoe_list:
        print("No shoes in the list.")
        return

    max_shoe = max(shoe_list, key=lambda s: s.quantity)
    print(f"Shoe with highest stock: {max_shoe.product} "
          f"({max_shoe.quantity}) - FOR SALE!")
    return max_shoe


def update_inventory_file():
    """Update the inventory.txt file with the latest shoe data."""
    try:
        with open("inventory.txt", "w") as file:
            file.write("Country,Code,Product,Cost,Quantity\n")
            for shoe in shoe_list:
                file.write(f"{shoe.country},{shoe.code},{shoe.product},"
                           f"{shoe.cost},{shoe.quantity}\n")
        print("Inventory file updated successfully.")
    except Exception as e:
        print(f"Error updating inventory file: {e}")


# ========== Main Menu ==========
def main():
    """Main program menu for managing the shoe inventory."""
    while True:
        print("\n===== SHOE INVENTORY MENU =====")
        print("1. Read shoe data from file")
        print("2. Capture new shoe")
        print("3. View all shoes")
        print("4. Restock lowest quantity")
        print("5. Search shoe by code")
        print("6. View value per item")
        print("7. Show shoe with highest quantity")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            read_shoes_data()
        elif choice == "2":
            capture_shoes()
        elif choice == "3":
            view_all()
        elif choice == "4":
            re_stock()
        elif choice == "5":
            search_shoe()
        elif choice == "6":
            value_per_item()
        elif choice == "7":
            highest_qty()
        elif choice == "8":
            print("Exiting program... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
