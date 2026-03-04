import queue

def format_number(num):
    'Форматирует число для вывода без .0 у целых чисел'
    if isinstance(num, float) and num.is_integer(): #Проверка является ли число флоат с целым значением
        return str(int(num))
    else:
        s = str(num)  # Преобразуем в строку и Убираем лишние нули в конце для дробных чисел
        if '.' in s:
            s = s.rstrip('0').rstrip('.') #Удаление ноль и точку
        return s

def read_sequence(prompt):
    'Читает последовательность чисел с клавиатуры'
    print(prompt) #Выводим приглашение к вводу
    sequence = [] #Список для хранения введенных чисел
    while True:
        try:
            line = input().strip() #Читаем строку и убираем пробелы по краям
            if not line:  # Пустая строка - конец ввода
                break
            numbers = [] #Числа из текущей строки
            for x in line.split(): # Разбиваем строку и преобразуем в числа
                try:
                    num = int(x) # Пробуем преобразовать в int(целое число)  сначала, затем в float(вещественное)
                except ValueError:
                    num = float(x)
                numbers.append(num)
            sequence.extend(numbers) #Добавляем все числа из текущей строки в общую последовательность
        except EOFError:
            break
        except ValueError:
            print("Ошибка ввода, попробуйте ещё раз")
    return sequence

def fill_queue(sequence):
    'Заполняет Queue элементами из последовательности'
    q = queue.Queue() #Создаем новую очередь
    for item in sequence: #Для каждого элемента в последовательности
        q.put(item) #Добавляем элемент в очередь
    return q

def queue_to_list(q):
    'Преобразует Queue в список (вспомогательная функция)'
    result = [] #Список результата
    while not q.empty(): #Пока очередь не пуста
        result.append(q.get()) #Излекаются элемента и добавляем их в список
    return result

def merge_queues(queue1, queue2):
    'Объединяет две возрастающие очереди в одну возрастающую'
    result = queue.Queue() #Создаем результурующую очередь
    list1 = queue_to_list(queue1)  # Преобразуем очереди в списки для удобства работы
    list2 = queue_to_list(queue2) # Слияние двух отсортированных списков
    i = j = 0 #Индексы для прохода по спискам
    while i < len(list1) and j < len(list2): #Проход по обоим спискам
        if list1[i] <= list2[j]:
            result.put(list1[i])
            i += 1
        else:
            result.put(list2[j])
            j += 1
    while i < len(list1): # Добавляем оставшиеся элементы из первого списка
        result.put(list1[i])
        i += 1
    while j < len(list2): # Добавляем оставшиеся элементы из второго списка
        result.put(list2[j])
        j += 1
    return result

def print_queue(q):
    'Выводит содержимое Queue на экран'
    elements = [] #Список для извлеченных элементов
    while not q.empty(): #Извлекаем все элементы из очереди
        elements.append(q.get())
    formatted = [format_number(x) for x in elements] # Форматируем и выводим
    print(" ".join(formatted)) #Вывод через пробел

def main(): # Ввод первой последовательности и Ввод второй последовательности
    seq1 = read_sequence(
        "Введите первую возрастающую последовательность (числа через пробел, пустая строка для завершения):")
    seq2 = read_sequence(
        "Введите вторую возрастающую последовательность (числа через пробел, пустая строка для завершения):")
    if seq1 != sorted(seq1): # Проверка на возрастание
        print("Предупреждение: первая последовательность не является возрастающей!")
    if seq2 != sorted(seq2):
        print("Предупреждение: вторая последовательность не является возрастающей!")
    queue1 = fill_queue(seq1) # Создаем очереди из последовательностей
    queue2 = fill_queue(seq2)
    result_queue = merge_queues(queue1, queue2) # Объединяем очереди
    print("Результат объединения:")  # Выводим результат
    print_queue(result_queue)

if __name__ == "__main__":
    main()