"""
The test e_commerce app
"""

class ECommerceApp:
    """Simple e-commerce app: users, products, cart and checkout"""

    def __init__(self):
        self.users = {}  # Changed to a dictionary to store usernames and passwords
        self.products = {'apple': 1.0, 'banana': 0.5, 'orange': 0.75}
        self.cart = {}


    def register_user(self, username, password):
        """Registers a new user. Returns False if the username is taken"""
        if username in self.users:
            return False  # User already exists
        self.users[username] = password  # Store the username and password
        return True


    def list_products(self):
        """Returns the products with their prices"""
        return self.products


    def add_to_cart(self, username, product, quantity):
        """Adds a product to the cart. Returns False for an unknown user or product"""
        if username not in self.users or product not in self.products:
            return False  # Invalid user or product
        if product in self.cart:
            self.cart[product] += quantity  # Update quantity if product is already in cart
        else:
            self.cart[product] = quantity  # Add product to cart
        return True


    def checkout(self):
        """Returns the cart total and clears the cart"""
        total = sum(self.products[product] * quantity for product, quantity in self.cart.items())
        self.cart.clear()  # Clear the cart after checkout
        return total
