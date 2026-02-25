def find_triangle(dots: list) -> (bool, list):
    flag = False
    triangle = []
    mx_dots_in_cnt = 0
    for i in range(len(dots)):
        for j in range(i + 1, len(dots)):
            for k in range(j + 1, len(dots)):
                dots_in_cnt = 0
                for m in range(len(dots)):
                    if dots[m] != dots[i] and dots[m] != dots[j] and dots[m] != dots[k]:
                        if is_dot_inside(dots[i], dots[j], dots[k], dots[m]):
                            dots_in_cnt += 1
                if dots_in_cnt > mx_dots_in_cnt:
                    mx_dots_in_cnt = dots_in_cnt
                    triangle = [dots[i], dots[j], dots[k]]
                    flag = True
    return flag, triangle

def is_dot_inside(dot1: tuple[int, int], dot2: tuple[int, int], dot3: tuple[int, int], target_dot: tuple[int, int]) -> bool:
    x1, y1 = dot1
    x2, y2 = dot2
    x3, y3 = dot3
    x4, y4 = target_dot
    flag = False
    if ((x1 - x4) * (y2 - y1) - (x2 - x1) * (y1 - y4) > 0) and ((x2 - x4) * (y3 - y2) - (x3 - x2) * (y2 - y4) > 0) and \
            ((x3 - x4) * (y1 - y3) - (x1 - x3) * (y3 - y4) > 0):
        flag = True
    elif ((x1 - x4) * (y2 - y1) - (x2 - x1) * (y1 - y4) < 0) and ((x2 - x4) * (y3 - y2) - (x3 - x2) * (y2 - y4) < 0) and \
            ((x3 - x4) * (y1 - y3) - (x1 - x3) * (y3 - y4) < 0):
        flag = True
    return flag
