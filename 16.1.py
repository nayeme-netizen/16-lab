class Node:
    'Класс узла связного списка'
    def __init__(self, data): #Конструктор узла
        self.data = data #Хранит значение элемента (полезная нагрузка)
        self.next = None #Указатель на следующий узел (поле для связи со следующим элементом)

class LinkedList:
    'Класс однонаправленного связного списка'
    def __init__(self): #Конструктор списка
        self.head = None #Голова
        self.tail = None #Хвост
        self.size = 0 #Количество элементов

    def append(self, data):
        'Добавление элемента в конец списка'
        new_node = Node(data) #Новый узел
        if self.head is None: #Если список пуст
            self.head = new_node #Новый узел - голова и хвост
            self.tail = new_node #Если не пустой
        else:
            self.tail.next = new_node #Хвост становится новым элементом
            self.tail = new_node #Новый узел становится последним
        self.size += 1 #Увеличиваем счетчик
        print(f"✓ Элемент {data} добавлен в конец списка")

    def pop_first(self):
        'Удаление элемента из начала списка'
        if self.head is None:
            print("✗ Список пуст. Невозможно удалить элемент из начала.")
            return None
        removed_data = self.head.data #Сохраняем данные после удаления
        self.head = self.head.next #Головой становится следующий узел
        if self.head is None: #Если после удаления список пуст
            self.tail = None #Обнуляем и хвост
        self.size -= 1 #Уменьшаем размер
        print(f"✓ Элемент {removed_data} удален из начала списка")
        return removed_data

    def pop_last(self):
        'Удаление элемента из конца списка'
        if self.head is None:
            print("✗ Список пуст. Невозможно удалить элемент из конца.")
            return None
        if self.head == self.tail: #Если только один элемент
            removed_data = self.head.data
            self.head = None #Обнуляем голову и хвост
            self.tail = None
        else: #Если несколько элементов
            current = self.head
            while current.next != self.tail: #Ищем предпоследний элемент
                current = current.next
            removed_data = self.tail.data
            current.next = None #Предпоследний становится последним
            self.tail = current #Обновляем хвост
        self.size -= 1
        print(f"✓ Элемент {removed_data} удален из конца списка")
        return removed_data

    def find_index(self, value):
        'Поиск первого вхождения элемента с заданным значением'
        current = self.head
        index = 0
        while current is not None: #Пока не дошли до конца
            if current.data == value: #Если нашли искомое
                print(f"✓ Элемент со значением {value} найден по индексу {index}")
                return index
            current = current.next #Переходим к следующему
            index += 1
        print(f"✗ Элемент со значением {value} не найден") #Если не нашли
        return -1

    def display(self):
        'Вывод всех элементов списка'
        if self.head is None:
            print("Список пуст")
            return
        elements = []
        current = self.head
        while current is not None: #Собираем все элементы
            elements.append(str(current.data))
            current = current.next
        print(" → ".join(elements)) #Вывод
        print(f"Размер списка: {self.size}")

    def clear(self):
        'Очистка списка'
        self.head = None #Убираем голову
        self.tail = None #Убираем хвост
        self.size = 0 #Обнуляем размер
        print("✓ Список очищен")

def print_menu():
    'Вывод меню на экран'
    print("\n" + "=" * 50) #Разделитель
    print("МЕНЮ УПРАВЛЕНИЯ СВЯЗНЫМ СПИСКОМ")
    print("=" * 50)
    print("1. Добавить элемент в конец списка")
    print("2. Удалить элемент из начала списка")
    print("3. Удалить элемент из конца списка")
    print("4. Найти индекс элемента по значению")
    print("5. Показать весь список")
    print("6. Очистить список")
    print("0. Выход")
    print("=" * 50)

def main():
    'Главная функция с ручным вводом данных'
    my_list = LinkedList() #Создаем пустой список
    print("Программа для работы со связным списком")
    print("Создан пустой список")
    while True: #Бесконечный цикл меню
        print_menu()
        choice = input("Выберите действие (0-6): ").strip() #Получаем выбор меню
        if choice == '1': #Добавление
            try:  # Добавление элемента
                value = int(input("Введите целое число для добавления: "))
                my_list.append(value)
            except ValueError:
                print("✗ Ошибка: введите корректное целое число")
        elif choice == '2':
            my_list.pop_first() # Удаление из начала
        elif choice == '3':
            my_list.pop_last() # Удаление из конца
        elif choice == '4':  # Поиск элемента
            try:
                value = int(input("Введите значение для поиска: ")) #Преобразовываем в число
                my_list.find_index(value) #Если получилось добавляем
            except ValueError: #Обработка ситуации, когда вводится не число
                print("✗ Ошибка: введите корректное целое число")
        elif choice == '5':
            print("\nТЕКУЩЕЕ СОСТОЯНИЕ СПИСКА:")  # Показать список
            my_list.display()
        elif choice == '6':
            my_list.clear()  # Очистить список
        elif choice == '0':
            print("Программа завершена. До свидания!")  # Выход
            break
        else:
            print("✗ Неверный выбор. Пожалуйста, введите число от 0 до 6.")

if __name__ == "__main__": #Проверка, что файл запущен напрямую(не импортирован)
    main() #Запуск главной функции