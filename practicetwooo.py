class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_info(self):
        return f"{self.name} - ${self.price:.2f}"

    def apply_discount(self, percent):
        self.price = self.price * (1 - percent /100)


class Book(Product):
    def __init__(self, name, price, author):
        #Initialize the inherited Product attributes
        super().__init__(name,price)

        self.author = author

    def display_info(self):
        return f"{super().display_info()} | Author: {self.author}"

class VideoGame(Product):
    def __init__(self, name, price, console):
        super().__init__(name, price)

        self.console = console

    def display_info(self):
        return f"{super().display_info()} | Console: {self.console}"
    

b = Book()

b.display_info
