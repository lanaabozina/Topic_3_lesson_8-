# Считываю грузоподъёмность и количество рыбаков
m = int(input())
n = int(input())

# Создаю пустой список и наполняю его весами
weights = []
for i in range(n):
    weight = int(input())
    weights.append(weight)

# Сортирую список от лёгких к тяжёлым
weights.sort()

# Указатели на самого лёгкого (в начале) и самого тяжёлого (в конце)
left = 0
right = n - 1
boats = 0

# Пока рыбаки не закончились
while left <= right:
    # Пробую посадить самого тяжёлого и самого лёгкого вместе
    if weights[left] + weights[right] <= m:
        # Если влезли, то лёгкий тоже уплывает
        left = left + 1
    
    # Тяжёлый уплывает в любом случае (либо с лёгким, либо один)
    right = right - 1
    # Считаю лодку
    boats = boats + 1

print(boats)

# GitHub: https://github.com/lanaabozina/Topic_3_lesson_8-.git