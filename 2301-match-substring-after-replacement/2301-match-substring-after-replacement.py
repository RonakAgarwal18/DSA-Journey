class Solution:
    def matchReplacement(
        self, s: str, sub: str, mappings: list[list[str]]
    ) -> bool:
        positions = {}
        for j, ch in enumerate(sub):
            positions[ch] = positions.get(ch, 0) | (1 << j)

        allowed = positions.copy()
        for old, new in mappings:
            allowed[new] = allowed.get(new, 0) | positions.get(old, 0)

        active = 0
        last = 1 << (len(sub) - 1)

        for ch in s:
            active = ((active << 1) | 1) & allowed.get(ch, 0)
            if active & last:
                return True

        return False