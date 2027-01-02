class Solution:
    def secondHighest(self, s: str) -> int:
        found = False
        for ch in "9876543210":
            if ch in s:
                if found:
                    return int(ch)
                found = True
        return -1