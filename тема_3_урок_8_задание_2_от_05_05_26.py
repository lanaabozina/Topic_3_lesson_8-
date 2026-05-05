# Считываю количество элементов
n = int(input())

# Считываю все числа из одной строки и превращаю их в список
numbers = input().split()

# Создаю новый пустой список для результата
result = []

# 1. Сначала добавляю в новый список самый последний элемент
last_index = n - 1
result.append(numbers[last_index])

# 2. Затем в цикле добавляю все элементы от самого первого до предпоследнего
for i in range(n - 1):
    result.append(numbers[i])

# Вывожу результат
print(*(result))

# GitHub: https://github.com/lanaabozina/Topic_3_lesson_8-.git