


# task 2

def recursive_sum(numbers):
    try:

        if not isinstance(numbers, list):
            raise TypeError("Вхідні дані повинні бути списком.")

        for element in numbers:
            if not isinstance(element, (int, float)):
                raise ValueError("Список повинен містити лише числа.")

        if len(numbers) == 0:
            return 0

        return numbers[0] + recursive_sum(numbers[1:])

    except (TypeError, ValueError) as error:
        print(f"Помилка: {error}")

        return None


# task 3
class CustomStopIterator:
    def __init__(self, data):
        if not hasattr(data, "__iter__"):
            raise TypeError("Об'єкт не є ітерованим.")
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration

        element = self.data[self.index]
        self.index += 1

        if element == "STOP":
            raise StopIteration

        return element

# task 4

def even_number_generator(start, end):
    try:
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("Початок і кінець діапазону повинні бути цілими числами.")
        if start > end:
            raise ValueError("Початкове значення має бути меншим або рівним кінцевому.")

        for number in range(start, end + 1):
            if number % 2 == 0:
                yield number

    except (TypeError, ValueError) as error:
        print(f"Помилка: {error}")

        return

print("Тест 1:")
gen1 = even_number_generator(1, 10)
for num in gen1:
    print(num)


print("\nТест 2:")
gen2 = even_number_generator("a", 10)
if gen2: 
    for num in gen2:
        print(num)
