class Calculator:
    def __init__(self):
        'Инициализация калькулятора'
        self.current_value = 0.0  # Текущее значение(начинается с нуля)
        self.history_stack = []  # Стек для хранения предыдущих значений (история)
        self.redo_stack = []  # Стек для отменённых значений (redo)

    def apply_operation(self, operation, num):
        'Применяет арифметическую операцию'
        self.history_stack.append(self.current_value)  # Сохраняем текущее значение в историю перед изменением
        if operation == '+': # Выполняем операцию
            self.current_value += num
        elif operation == '-':
            self.current_value -= num
        elif operation == '*':
            self.current_value *= num
        elif operation == '/':
            if num == 0: # Не было деления на ноль
                print("Ошибка: деление на ноль")
                self.history_stack.pop()  # Убираем сохранённое значение
                return
            self.current_value /= num
        self.redo_stack.clear() # После нового действия очищаем стек redo

    def undo(self):
        'Отменяет последнее действие'
        if self.history_stack: # Проверяем, есть ли что отменять
            self.redo_stack.append(self.current_value)  # Текущее значение сохраняем в стек redo(чтобы потом можно было вернуть)
            self.current_value = self.history_stack.pop()  # Восстанавливаем предыдущее значение

    def redo(self):
        'Возвращает отменённое действие'
        if self.redo_stack: # Проверяем, есть ли что возвращать
            self.history_stack.append(self.current_value) # Текущее значение сохраняем в историю
            self.current_value = self.redo_stack.pop() # Восстанавливаем значение из стека redo

    def format_value(self, value):
        'Форматирует число для вывода без лишних .0 у целых чисел'
        if value.is_integer():  # Проверяем, является ли число целым
            return str(int(value))
        else:
            s = str(value) # Для нецелых чисел убираем лишние нули в конце  # Но оставляем нужную точность
            if '.' in s:
                s = s.rstrip('0').rstrip('.') # Убираем лишние нули в конце
            return s

def main():
    calc = Calculator()
    print(calc.format_value(calc.current_value)) # Сначала выводим начальное значение
    while True:
        command = input().strip() #Команда пользователя
        if command == "stop":
            break #Выход из программы
        elif command == "undo":
            calc.undo()
            print(calc.format_value(calc.current_value))
        elif command == "redo":
            calc.redo()
            print(calc.format_value(calc.current_value))
        else:
            parts = command.split()  # Разбираем команду вида "+ 5"
            if len(parts) == 2:
                op = parts[0]
                try:
                    num = float(parts[1]) #Преобразуем число
                    if op in ['+', '-', '*', '/']: #Проверка оперции
                        calc.apply_operation(op, num)
                        print(calc.format_value(calc.current_value))
                except ValueError:
                    pass # Если число некорректное, ничего не делаем

if __name__ == "__main__":
    main()

'''+ 5
* 3
- 18
/ 4
* -8
undo
undo
undo
redo
+ 7
stop'''