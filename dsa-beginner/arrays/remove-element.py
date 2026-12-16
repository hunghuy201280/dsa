class Solution(object):
    # 1: remove use arr
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        """
        [0,1,2,2,3,0,4,2] 2
        [0,1,2,3,0,4,2]
        """
        i = 0
        removed = 0
        while i < len(nums) - removed:
            if nums[i] == val:
                for k in range(i, len(nums) - removed - 1):
                    nums[k] = nums[k + 1]
                i -= 1
                removed += 1
            i += 1
        return len(nums) - removed

    # 2: swap index not equal to right and decrease right each time
    def removeElement2(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        """
        [0,1,2,2,3,0,4,2] 2
        [0,1,2,3,0,4,2]
        """
        removed = 0
        rI = len(nums) - 1
        i = 0
        while i < len(nums) - removed and i <= rI:
            if nums[i] == val:
                nums[i] = nums[rI]
                rI -= 1
                i -= 1 # to check pos i again
                removed += 1
            i += 1
        return len(nums) - removed


if __name__ == "__main__":
    s = Solution()
    # res = s.removeElement([0, 1, 2, 2, 3, 0, 4, 2], 2)
    res = s.removeElement2([0, 1, 2, 2, 3, 0, 4, 2], 2)
    print(res)
