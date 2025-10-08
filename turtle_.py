from turtle import *

# Настройка
speed(1)
pensize(3)
color('green')
fillcolor('darkgreen')

# Ствол
penup()
goto(0, -150)
pendown()
color('brown')
begin_fill()
goto(-10, -150)
for _ in range(2):
    forward(20)
    left(90)
    forward(40)
    left(90)
end_fill()

# Ярусы елки
color('green')
fillcolor('green')
y_positions = [-110, -70, -30, 10]
widths = [120, 90, 60, 30]

for y, width in zip(y_positions, widths):
    penup()
    goto(-width/2, y)
    pendown()
    begin_fill()
    goto(0, y + 40)        # Вершина треугольника
    goto(width/2, y)       # Правый угол
    goto(-width/2, y)      # Левый угол
    end_fill()

mainloop()