
# Тема: Классы. Объекты. Часть 1
# Задание 1
# Реализуйте класс «Автомобиль». Сохраните в классе: название модели, год выпуска, производителя,
# объем двигателя, цвет машины, цену. Реализуйте методы класса для ввода-вывода данных и других операций.
# Задание 2
# Реализуйте класс «Книга». Сохраните в классе: название книги, год издания, издателя, жанр, автора,
# цену. Реализуйте методы класса для ввода-вывода данных и других операций.
# Задание 3
# Реализуйте класс «Стадион». Сохраните в классе: название стадиона, дату открытия, страну,
# город, вместимость. Реализуйте методы класса для ввода-вывода данных и других операций.

#1-car
class Car:
    def __init__(self, model, year, manufacturer, engine_size, color, price):
        self.model = model
        self.year = year
        self.manufacturer = manufacturer
        self.engine_size = engine_size
        self.color = color
        self.price = price

    def display_info(self):
        print(f"model: {self.model}")
        print(f"model: {self.model}")
        print(f"manufacturer: {self.manufacturer}")
        print(f" engine size: {self.engine_size} л")
        print(f"color: {self.color}")
        print(f"price: ${self.price}")


    def input_info(self):
        self.model = input("enter model: ")
        self.year = int(input("enter year: "))
        self.manufacturer = input("enter manufacturer: ")
        self.engine_size = float(input("enter engine size: "))
        self.color = input("enter color: ")
        self.price = float(input("enter price: "))


#2-book
class Book:
    def __init__(self, title, year, publisher, genre, author, price):
        self.title = title
        self.year = year
        self.publisher = publisher
        self.genre = genre
        self.author = author
        self.price = price

    def display_info(self):
        print(f":title {self.title}")
        print(f"year: {self.year}")
        print(f"publisher: {self.publisher}")
        print(f"genre: {self.genre}")
        print(f"author: {self.author}")
        print(f"price: ${self.price}")


    def input_info(self):
        self.title = input("enter title: ")
        self.year = int(input("enter year: "))
        self.publisher = input("enter publisher: ")
        self.genre = float(input("enter genre: "))
        self.author = input("enter author: ")
        self.price = float(input("enter price: "))


#3-stadium

class Stadium:
    def __init__(self, name, opening_date, country, city, capacity):
        self.name = name
        self.opening_date = opening_date
        self.country = country
        self.city = city
        self.capacity = capacity

    def display_info(self):
        print(f"name: {self.name}")
        print(f"opening date: {self.opening_date}")
        print(f"country: {self.country}")
        print(f"city: {self.city}")
        print(f"capacity: {self.capacity} ")

    def input_info(self):
        self.name = input("enter name: ")
        self.opening_date = int(input("enter opening date: "))
        self.country = input("enter country: ")
        self.city = float(input("enter city: "))
        self.capacity = input("enter capacity: ")

