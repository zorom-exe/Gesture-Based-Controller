import math


def finger_ratio(points, tip, joint, base):
    return math.dist(points[tip], points[base]) / math.dist(points[joint], points[base])


def clearness(ratio):
    return min(1.0, 0.5 + abs(ratio - 1) * 2.5)


def detect_gesture(points):
    index = finger_ratio(points, 8, 6, 0)
    middle = finger_ratio(points, 12, 10, 0)
    ring = finger_ratio(points, 16, 14, 0)
    little = finger_ratio(points, 20, 18, 0)
    thumb = finger_ratio(points, 4, 3, 17)

    palm = math.dist(points[0], points[9])
    pinch_gap = math.dist(points[4], points[8]) / palm

    if pinch_gap < 0.35:
        return "Pinch", 1 - 0.5 * pinch_gap / 0.35

    fingers = [index, middle, ring, little]
    straight = [ratio > 1 for ratio in fingers]

    if thumb > 1 and straight == [True, True, True, True]:
        name, used = "Open Palm", fingers + [thumb]
    elif thumb < 1 and straight == [True, True, False, False]:
        name, used = "Peace", fingers + [thumb]
    elif thumb > 1 and straight == [True, True, False, False]:
        name, used = "YVL", fingers + [thumb]
    elif straight == [True, False, False, False]:
        name, used = "Pointing", fingers
    else:
        return "Unknown", 0.0

    return name, min(clearness(ratio) for ratio in used)