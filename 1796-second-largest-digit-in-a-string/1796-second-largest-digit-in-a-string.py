class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1

        for ch in s:
            if '0' <= ch <= '9':
                d = int(ch)
                if d > first:
                    first, second = d, first
                elif first > d > second:
                    second = d

        return second