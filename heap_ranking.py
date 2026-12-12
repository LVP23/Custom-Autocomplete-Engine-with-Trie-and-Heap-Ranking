
import heapq


class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, word, frequency):
        heapq.heappush(
            self.heap,
            (-frequency, word)
        )

    def get_top_suggestions(self, limit=5):
        suggestions = []

        for _ in range(min(limit, len(self.heap))):
            frequency, word = heapq.heappop(self.heap)

            suggestions.append(
                (word, -frequency)
            )

        return suggestions


def rank_suggestions(words, limit=5):
    heap = MaxHeap()

    for word, frequency in words:
        heap.insert(word, frequency)

    return heap.get_top_suggestions(limit)
