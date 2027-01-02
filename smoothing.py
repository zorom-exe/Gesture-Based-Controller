class Debouncer:
    def __init__(self, frames=4):
        self.frames = frames
        self.stable = "Unknown"
        self.candidate = "Unknown"
        self.count = 0

    def update(self, name):
        if name == self.candidate:
            self.count += 1
        else:
            self.candidate = name
            self.count = 1

        if self.count >= self.frames:
            self.stable = name
        return self.stable
class Smoother:
    def __init__(self, alpha=0.5):
        self.alpha = alpha
        self.point = None

    def update(self, point):
        if self.point is None:
            self.point = point
        else:
            x = self.alpha * point[0] + (1 - self.alpha) * self.point[0]
            y = self.alpha * point[1] + (1 - self.alpha) * self.point[1]
            self.point = (x, y)
        return (int(self.point[0]), int(self.point[1]))

    def reset(self):
        self.point = None