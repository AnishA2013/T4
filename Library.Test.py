class Book:

    def __init__(self, title, author, is_borrowed):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed
        self.is_borrowed = False
    
    def borrow(self):

        print(f"You have borrowed '{self.title}' by {self.author}.")
        self.is_borrowed = True
    
    def return_book(self):

        print(f"You have returned '{self.title}' by {self.author}.")
        self.is_borrowed = False


Fairy_Tale = Book("Snow White", "Brothers Grimm", False)
Non_Fiction = Book("Sapiens: A Brief History of Humankind", "Yuval Noah Harari", False)
Study_Guide = Book("The Study Skills Handbook", "Stella Cottrell", False)

while True:
    output_book = input("Enter the title of the book you want to borrow:(Snow White/Sapiens/The Study Skills Handbook) ")
    if output_book == "Snow White":
        if not Fairy_Tale.is_borrowed:
            Fairy_Tale.borrow()
        else:
            print("Sorry, 'Snow White' is currently borrowed.")
    elif output_book == "Sapiens":
        if not Non_Fiction.is_borrowed:
            Non_Fiction.borrow()
        else:
            print("Sorry, 'Sapiens: A Brief History of Humankind' is currently borrowed.")
    elif output_book == "The Study Skills Handbook":
        if not Study_Guide.is_borrowed:
            Study_Guide.borrow()
        else:
            print("Sorry, 'The Study Skills Handbook' is currently borrowed.")
    else:
        print("Sorry, we don't have that book in our library.")
        
        
        
    return_input = input("Do you want to return a book? (yes/no) ")
    if return_input == "yes".lower() == "yes":
        input_book = input("Enter the title of the book you want to return: (Snow White/Sapiens/The Study Skills Handbook) ")
        if input_book == "Snow White":
            if Fairy_Tale.is_borrowed:
                Fairy_Tale.return_book()
            else:
                print("You haven't borrowed 'Snow White'.")
        elif input_book == "Sapiens":
            if Non_Fiction.is_borrowed:
                Non_Fiction.return_book()
            else:
                print("You haven't borrowed 'Sapiens: A Brief History of Humankind'.")
        elif input_book == "The Study Skills Handbook":
            if Study_Guide.is_borrowed:
                Study_Guide.return_book()
            else:
                print("You haven't borrowed 'The Study Skills Handbook'.")
        else:
            print("Sorry, we don't have that book in our library.")
    else:
        print("Okay, have a great day!")