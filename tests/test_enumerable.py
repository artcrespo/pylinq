from pylinq.linq import Enumerable


class EmptyValueError(Exception):
    pass


class InvalidAgeError(Exception):
    pass


class Student:
    def __init__(self, name, age, grade):
        self.__name = name
        self.__age = age
        self.__grade = grade

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if value != "":
            self.__name = value
        else:
            raise EmptyValueError("Error: Name is empty")

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if isinstance(value, int) and value >= 0:
            self.__age = value
        else:
            raise InvalidAgeError("Error: Invalid age")

    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, value):
        if value != "":
            self.__grade = value
        else:
            raise EmptyValueError("Error: Grade is empty")


def test__enumerable__where__correctly():
    # arrange
    target = Enumerable([
        Student("John Doe", 18, 'A'),
        Student("Jane Smith", 20, 'B'),
        Student("Alice Johnson", 19, 'C'),
        Student("Bob Brown", 22, 'A'),
        Student("Eva White", 21, 'B'),
        Student("Charlie Black", 25, 'C'),
        Student("Grace Green", 23, 'A'),
        Student("David Lee", 24, 'B'),
        Student("Sophia Taylor", 20, 'C'),
    ])

    # act
    filtered = target.where(lambda student: student.name.startswith('J'))

    for s in filtered:
        name = s.name

    # assert
    assert filtered.count() == 2


def test__enumerable__where_order_by__correctly():
    # arrange
    target = Enumerable([
        Student("John Doe", 18, 'A'),
        Student("Jane Smith", 20, 'B'),
        Student("Alice Johnson", 19, 'C'),
        Student("Bob Brown", 22, 'A'),
        Student("Eva White", 21, 'B'),
        Student("Charlie Black", 25, 'C'),
        Student("Grace Green", 23, 'A'),
        Student("David Lee", 24, 'B'),
        Student("Sophia Taylor", 20, 'C'),
    ])

    # act
    filtered = target.order_by(lambda s: s.age).where(lambda s: s.name.startswith('J'))

    for s in filtered:
        name = s.name

    # assert
    assert filtered.count() == 2
