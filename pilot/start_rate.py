"""Local submission rate; distinct from durable active-job slots."""

from collections import deque
import math
from threading import Lock
from time import monotonic


class StartGate:
    def __init__(self, burst=5, window_seconds=60, clock=monotonic):
        if (type(burst) is not int or burst < 1
                or type(window_seconds) not in (int, float)
                or not math.isfinite(window_seconds) or window_seconds <= 0):
            raise ValueError("INVALID_START_RATE_CONFIGURATION")
        self.burst, self.window, self.clock = burst, window_seconds, clock
        self.starts, self.lock = deque(), Lock()

    def admit(self):
        with self.lock:
            now = self.clock()
            while self.starts and self.starts[0] <= now - self.window:
                self.starts.popleft()
            if len(self.starts) >= self.burst:
                return max(1, math.ceil(self.starts[0] + self.window - now))
            self.starts.append(now)
            return None
