class Solution(object):
    # 1st: use remove middle
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        """
        [0,0,1,1,1,2,2,3,3,4]
        [0,0,1,1,1,2,2,3,4,]
        
        """
        seen = set()
        removed = 0
        i = 0
        while i < len(nums) - removed:
            if nums[i] in seen:
                removed += 1
                for j in range(i, len(nums) - 1, 1):
                    nums[j] = nums[j + 1]
                i -= 1

            seen.add(nums[i])
            i += 1

        return len(nums) - removed

    # 2: fill the next unique index
    def removeDuplicates2(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        """
        next 3
        i 4
        [0,0,1,1,1,2,2,3,3,4]
        [0,1,1,1,2,2,3,4,]
        [0,1,2,1,2,2,3,4,]
        
        """
        nextUniqueIndex = 1  # since 0 alr unique
        for i in range(len(nums)):
            if nums[i] != nums[nextUniqueIndex - 1]: #nextUniqueIndex - 1 is last unique index
                nums[nextUniqueIndex] = nums[i]
                nextUniqueIndex += 1

        return nextUniqueIndex


if __name__ == "__main__":
    s = Solution()
    # res = s.removeDuplicates([1,1])
    res = s.removeDuplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4])
    # res = s.removeDuplicates([1,2,2])
    print(res)
