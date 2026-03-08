from shapes import Point, Line, Circle, Square
from storage import add_shape, delete_shape, get_all

while True:
    cmd = input("> ").strip()

    if cmd == "exit":
        break

    elif cmd == "list":
        print("Фигуры: ")
        for i, shape in enumerate(get_all()):
            if isinstance(shape, Point):
                print(f"{i}: Точка ({shape.x}, {shape.y})")
            elif isinstance(shape, Line):
                print(f"{i}: Отрезок ({shape.x1},{shape.y1})→({shape.x2},{shape.y2})")
            elif isinstance(shape, Circle):
                print(f"{i}: Круг центр({shape.cx},{shape.cy}) R={shape.r}")
            elif isinstance(shape, Square):
                print(f"{i}: Квадрат левый верх({shape.x},{shape.y}) сторона {shape.side}")

    elif cmd.startswith("create point"):
        parts = cmd.split()
        # create point 10 20
        x = int(parts[2])
        y = int(parts[3])
        add_shape(Point(x, y))
        print(f"Точка ({x},{y}) создана")

    elif cmd.startswith("create line"):
        parts = cmd.split()
        # create line 0 0 10 10
        x1, y1, x2, y2 = map(int, parts[2:6])
        add_shape(Line(x1, y1, x2, y2))
        print(f"Отрезок ({x1},{y1})→({x2},{y2}) создан")

    elif cmd.startswith("create circle"):
        parts = cmd.split()
        # create circle 0 0 5
        cx, cy, r = map(int, parts[2:5])
        add_shape(Circle(cx, cy, r))
        print(f"Круг центр({cx},{cy}) R={r} создан")

    elif cmd.startswith("create square"):
        parts = cmd.split()
        # create square 0 0 10
        x, y, side = map(int, parts[2:5])
        add_shape(Square(x, y, side))
        print(f"Квадрат ({x},{y}), сторона {side} создан")

    elif cmd.startswith("delete"):
        index = int(cmd.split()[1])
        if delete_shape(index):
            print(f"Фигура {index} удалена")
        else:
            print(f"Нет фигуры с индексом {index}")

    else:
        print("Неизвестная команда. Пиши: create point/line/circle/square X Y ...")