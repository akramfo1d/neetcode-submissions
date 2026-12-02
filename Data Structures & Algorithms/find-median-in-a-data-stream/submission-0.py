import heapq

class MedianFinder:

    def __init__(self):
        # Two heaps: small (max heap) and large (min heap)
        # Heaps should have equal size or differ by at most 1
        self.small, self.large = [], []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)

        # Ensure every number in small <= every number in large
        if (self.small and self.large and
            (-self.small[0]) > self.large[0]):

            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # Ensure heaps have balanced sizes
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]

        if len(self.large) > len(self.small):
            return self.large[0]

        return (-self.small[0] + self.large[0]) / 2