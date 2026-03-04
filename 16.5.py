from collections import Counter

def find_least_frequent_number():
    'Находит число, которое встречается реже всего в последовательности, введенной пользователем.'
    input_str = input("Введите последовательность чисел через пробел: ")
    numbers = [int(x) for x in input_str.split()] # Преобразуем строку в список чисел # Используем list comprehension для преобразования каждого элемента в число# split() разбивает строку на части по пробелам
    counter = Counter(numbers) # Создаем объект Counter для подсчета частоты каждого числа # Counter автоматически подсчитывает, сколько раз встречается каждое число
    min_frequency = min(counter.values()) # Находим минимальную частоту встречаемости # counter.values() возвращает все значения частот

    # Находим все числа с минимальной частотой
    least_frequent_numbers = [num for num, freq in counter.items() if freq == min_frequency] # Используем list comprehension для отбора элементов, у которых частота равна минимальной
    result = least_frequent_numbers[0]  # Выбираем первый элемент из списка чисел с минимальной частотой
    print(f"Число, встречающееся реже всего: {result}")  # (можно выбрать любой, так как по условию подходит любое из них)
    print(f"\nСтатистика встречаемости:")  # Выведем всю статистику
    for num, freq in counter.items():
        print(f"Число {num} встречается {freq} раз(а)")

# Вызов функции
if __name__ == "__main__":
    find_least_frequent_number()