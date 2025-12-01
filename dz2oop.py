#Задание 1
class Engine:
    """Базовый класс для двигателя"""

    def start_engine(self):
        print("Двигатель запущен")

    def stop_engine(self):
        print("Двигатель остановлен")


class Vehicle:
    """Базовый класс для транспорта"""

    def __init__(self, max_speed):
        self.max_speed = max_speed

    def drive(self):
        print(f"Движение на максимальной скорости {self.max_speed} км/ч")


class Car(Engine, Vehicle):
    """Класс Машина"""

    def __init__(self, model, max_speed):
        Vehicle.__init__(self, max_speed)
        self.model = model

    def drive(self):
        print(f"Автомобиль {self.model} движется со скоростью {self.max_speed} км/ч")


class Boat(Engine, Vehicle):
    """Класс Лодка"""

    def __init__(self, boat_type, max_speed):
        Vehicle.__init__(self, max_speed)
        self.type = boat_type

    def drive(self):
        print(f"Лодка типа '{self.type}' движется со скоростью {self.max_speed} км/ч")


class AmphibiousVehicle(Car, Boat):
    """Класс Амфибия"""

    def __init__(self, model, boat_type, max_speed, is_on_land=True):
        Vehicle.__init__(self, max_speed)
        self.model = model
        self.type = boat_type
        self.is_on_land = is_on_land  # True — на суше, False — на воде

    def drive(self):
        if self.is_on_land:
            print(f"Амфибия (как авто) {self.model} движется со скоростью {self.max_speed} км/ч")
        else:
            print(f"Амфибия (как лодка) типа '{self.type}' движется со скоростью {self.max_speed} км/ч")

#Задание 2
class Book:
    """Класс Книга"""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        self._author = value

    @property
    def pages(self):
        return self._pages

    @pages.setter
    def pages(self, value):
        if value <= 0:
            raise ValueError("Количество страниц должно быть положительным числом")
        self._pages = value

    def __str__(self):
        return f"'{self.title}' — {self.author}, {self.pages} стр."

    def __lt__(self, other): return self.pages < other.pages
    def __le__(self, other): return self.pages <= other.pages
    def __eq__(self, other): return self.pages == other.pages
    def __ne__(self, other): return self.pages != other.pages
    def __gt__(self, other): return self.pages > other.pages
    def __ge__(self, other): return self.pages >= other.pages


class Library:
    """Класс Библиотека"""

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def __iadd__(self, book):
        self.add_book(book)
        return self

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)

    def __isub__(self, book):
        self.remove_book(book)
        return self

    def __contains__(self, book):
        return book in self.books

    def __len__(self):
        return len(self.books)

if __name__ == "__main__":
    print("=== ТЕСТ АМФИБИИ ===")
    amphi = AmphibiousVehicle("AmphiX", "моторная", 75)

    amphi.start_engine()
    amphi.drive()

    amphi.is_on_land = False  # теперь на воде
    amphi.drive()

    amphi.stop_engine()

    print("\n=== ТЕСТ БИБЛИОТЕКИ ===")
    book1 = Book("1984", "Джордж Оруэлл", 300)
    book2 = Book("Дюна", "Фрэнк Герберт", 500)

    library = Library()

    library += book1
    library += book2

    print("Количество книг:", len(library))
    print("Есть ли книга '1984'?", book1 in library)
    print("Сравнение страниц (1984 < Дюна):", book1 < book2)

    library -= book1
    print("После удаления книг:", len(library))

    print("Инфо о книге:", str(book2))
