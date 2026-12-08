#Задача 1 move_zeros
def move_zeros(numbers):
    zeros = []
    non_zeros =[]
    for i in numbers:
        if  i != 0:
            non_zeros.append(i)
        else:
            zeros.append(i)
    return non_zeros + zeros

#Задача 2 longest_increasing_run(numbers)
def longest_increasing_run(numbers):
    if len(numbers) == 0:
        return 0
    current = 1
    best = 1
    for i in range(1,len(numbers)):
        if (numbers[i] > numbers[i-1]):
            current += 1
            if current > best:
                best = current
        else:
            current = 1
    return best

#Задача 3 Мой любимый линукс (устно могу ответить)
#Условие: В домашнем каталоге пользователя находится папка course.
# В ней есть data/input.txt и каталог scripts.
# Текущий каталог — ~/course/scripts.
# Какие из путей ведут к input.txt: data/input.txt, ../data/input.txt, ~/course/data/input.txt? Объясните каждый ответ.
# Что обозначают ., .. и ~ в путях командной оболочки?
# Вы выполнили cd .., а затем используете путь ../data/input.txt. Куда он ведёт?
# Ответ:
# 1.1)Нет. Т.к. мы находимся в каталоге scripts в котором нет данного файла
# 1.2) Ведет. Просто поднялись выше и перешли к файлу, так как он в папке course
# 1.3) Ведет. Указан прямой путь до файла. Всё хорошо.
# 2) Это обозначение текущего пути (где сейчас находимся), подняться на директорию выше, домашней директории соотвественно.
# 3) Никуда не ведет. Мы пришли в домашний каталог в котором нет такого файла, так как файл, который мы хотим найти лежит в папке, которая находится в домашней директории.
# Путь ведёт к ~/data/input.txt (в несуществующий файл/папку data внутри домашнего каталога, так как нужная нам data лежит глубже — в ~/course/data/input.txt).

#Задача 4 Мой любимый линукс (устно могу ответить)
#1 После cp файл появится в backup/report.txt, а исходный report.txt останется на месте. После mv файл окажется в backup/report.txt, а исходный из текущего каталога исчезнет.
#2 Нет, не изменится, потому что cp создаёт на диске отдельную независимую копию файла, а не ссылку на него.
#3 Команда переименует report.txt в final.txt в текущей директории (каталог не создаётся). Содержимое файла при этом не изменится.

#Задача 5 ООП: стек и отмена действий
class StackIterator:
    def __init__(self, items):
        self.items = items
        self.index = len(items) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < 0:
            raise StopIteration
        value = self.items[self.index]
        self.index = self.index - 1
        return value
class Stack:
    def __init__(self, iterable=None):
        self.items = []
        if iterable is not None:
            for item in iterable:
                self.push(item)

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if len(self.items) == 0:
            raise IndexError("Стек пуст")
        return self.items.pop()

    def peek(self):
        if len(self.items) == 0:
            raise IndexError("Стек пуст")
        return self.items[len(self.items) - 1]

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        if len(self.items) > 0:
            return True
        else:
            return False

    def __contains__(self, value):
        if value in self.items:
            return True
        else:
            return False

    def __repr__(self):
        return f"Stack({self.items})"

    def __iter__(self):
        return StackIterator(self.items)
