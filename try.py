""" from random import randint

r, o = (randint(0, 640), randint(0, 480))
print(r,o)
r %=r - r% 20,
o = o -o%20
print(r,o)
 """
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)
GRID_SIZE = 20

l = [(20, 240), (40, 240)]

direction = RIGHT
p, k = l[0]
x, y = RIGHT
g = (x * GRID_SIZE, y * GRID_SIZE)

list.insert(l, 0, g)
list.pop(l)
print(l)

        """Логика: с помощью индексов получаю значения кортежа направления, 
        умножаю на 20, также с помощью индексов прибавляю к голове,
        вставляю это значение с insert  в начало списка, сохраняю хвост,
        удаляю из списка последний элемент с pop"""

