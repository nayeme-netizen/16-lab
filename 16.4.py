from collections import deque #Импорт дек из модуля collections

def format_number(num):
    'Форматирует число для вывода без .0 у целых чисел'
    if isinstance(num, float) and num.is_integer(): #Проверяем является ли число флоат с целым значением
        return str(int(num)) # Убираем лишние нули в конце для дробных чисел(преобразуем в инт и в строку(убираем .0)
    s = str(num) #Для остальных чисел
    if '.' in s:
        s = s.rstrip('0').rstrip('.') #Удаление ноль и точку
    return s

def read_numbers():
    'Читает последовательность чисел с клавиатуры'
    print("Введите последовательность чисел (через пробел в одной строке):")
    line = input().strip() #Читаем строку и убираем пробелы по краям
    numbers = deque() #Создаем пустой дек
    for x in line.split(): #Разбиваем строку на части и каждую преобразуем в число
        try:
            numbers.append(int(x))  # Сначала пробуем как int
        except ValueError:
            numbers.append(float(x)) # Если не получилось, то как float
    return numbers

def reorder_deque(d):
    'Преобразует дек так, чтобы сначала шли отрицательные элементы, потом все остальные. Без использования списков'
    if not d:  #Проверка на пустой дек
        return d
    negative = deque()  # Создаем два временных дека для хранения отрицательных и неотрицательных
    non_negative = deque()
    original_length = len(d) # Проходим по исходному деку и распределяем элементы(запоминаем исходную длину, она будет менятся при извлечении)
    for _ in range(original_length):
        elem = d.popleft()  # Берем первый элемент(извлекаем из начала)
        if elem < 0:
            negative.append(elem)  # Отрицательные в один дек
        else:
            non_negative.append(elem)  # Остальные в другой дек
#Создаем новый дек
    result = deque() # Теперь собираем результат: сначала отрицательные, потом остальные
    while negative: # Добавляем все отрицательные
        result.append(negative.popleft())
    while non_negative: # Добавляем все неотрицательные
        result.append(non_negative.popleft())
    return result

def print_deque(d):
    'Выводит содержимое дека на экран'
    if not d:
        print("(пусто)")
        return
    formatted = [format_number(x) for x in d] #Форматируем каждый элемент для красивого вывода
    print(" ".join(formatted)) #Выводим через пробел

def main(): # Читаем исходную последовательность
    original_deque = read_numbers()
    print("\nИсходная последовательность:")
    print_deque(original_deque)
    result_deque = reorder_deque(original_deque)  # Преобразуем дек
    print("\nПреобразованная последовательность (отрицательные в начале):")
    print_deque(result_deque)

if __name__ == "__main__":
    main()