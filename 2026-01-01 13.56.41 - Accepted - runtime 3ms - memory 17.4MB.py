class Solution:
    def maximizeSquareHoleArea(self, n: int, m: int, hBars: List[int], vBars: List[int]) -> int:
        def maxConsecutive(bars):
            if not bars:
                return 1
            bars.sort()
            max_len = 1
            curr_len = 1
            for i in range(1, len(bars)):
                if bars[i] == bars[i-1] + 1:
                    curr_len += 1
                else:
                    curr_len = 1
                max_len = max(max_len, curr_len)
            return max_len + 1
        
        h_max = maxConsecutive(hBars)
        v_max = maxConsecutive(vBars)
        side = min(h_max, v_max)
        return side * side