class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price: {self.price:.2f}")
    def update_price(self, new_price):
        self.price = new_price
        print(f"Price updated to {self.price:.2f}")
book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 15.99)
book1.display_info()
print("\nUpdating the price...\n")
book1.update_price(12.49)
book1.display_info()
