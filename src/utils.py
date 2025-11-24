class ExponentialMovingAverage:
    """
    Exponential moving average filter for smoother cursor movement.
    """
    def __init__(self, alpha=0.1):
        self.alpha = alpha
        self.value = None

    def update(self, x, y):
        """
        Add new (x, y) and return smoothed values.
        """
        if self.value is None:
            self.value = (x, y)
        else:
            prev_x, prev_y = self.value
            self.value = (
                self.alpha * x + (1 - self.alpha) * prev_x,
                self.alpha * y + (1 - self.alpha) * prev_y
            )
        return self.value
