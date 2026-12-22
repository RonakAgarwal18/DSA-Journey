from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = Counter(s)
        remove = len(counts) - k

        if remove <= 0:
            return 0

        frequencies = sorted(counts.values())
        return sum(frequencies[:remove])