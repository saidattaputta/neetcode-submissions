class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left = 0
        right = len(heights)-1
        maxcap = 0

        while left < right:
            minh = min(heights[left],heights[right])
            width = right-left
            maxcap = max(maxcap,minh*width)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return maxcap