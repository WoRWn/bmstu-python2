def is_dot_valid(dot: str) -> (bool, str):
    flag = True
    prompt = ""
    if len(dot.split()) != 2:
        prompt = "Некорректный ввод"
        flag = False
    else:
        dot_x, dot_y = dot.split()
        try:
            int(dot_x)
        except ValueError:
            prompt = "Некорректный ввод X точки"
            flag = False
        try:
            int(dot_y)
        except ValueError:
            if not prompt:
                prompt = "Некорректный ввод Y точки"
                flag = False
        if int(dot_x) < 0 or int(dot_y) < 0:
            if not prompt:
                prompt = "Координаты должны быть неотрицательными"
                flag = False
    return flag, prompt


def is_radius_valid(radius: str) -> (bool, str):
    flag = True
    prompt = ""
    if not radius:
        prompt = "Некорректный ввод"
        flag = False
    else:
        try:
            int(radius)
        except ValueError:
            if not prompt:
                prompt = "Некорректный ввод радиуса"
                flag = False
        if int(radius) <= 0 and flag:
            if not prompt:
                prompt = "Некорректный ввод радиуса"
                flag = False
    return flag, prompt


def check_intersection(dot1: tuple[int, int], dot2: tuple[int, int], circle_x: int, circle_y: int,
                       radius: int) -> bool:
    x1, y1 = dot1
    x2, y2 = dot2
    A = y2 - y1
    B = x1 - x2
    C = x2 * y1 - x1 * y2
    flag = False
    dist = abs(A * circle_x + B * circle_y + C) / (A**2 + B**2)**0.5
    if dist < radius:
        flag = True
    return flag


def find_max_intersections_line(dots: list, circles: list) -> (bool, list):
    flag = False
    line = []
    max_intersections_count = 0
    for i in range(len(dots)):
        for j in range(i + 1, len(dots)):
            intersections_count = 0
            for circle in circles:
                if check_intersection(dots[i], dots[j], *circle):
                    intersections_count += 1
            if intersections_count > max_intersections_count:
                max_intersections_count = intersections_count
                line = [dots[i], dots[j]]
                flag = True
    return flag, line
