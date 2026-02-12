# data/rolling_buffer.py

from collections import deque

class RollingBuffer:
    def __init__(self, max_length=60):
        self.buffer = deque(maxlen=max_length)

    def add(self, value):
        self.buffer.append(value)

    def get_all(self):
        return list(self.buffer)
