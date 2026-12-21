class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        n=len(nums)
        res=[0]*(2*n)
        for i in range(n):
            res[i]=nums[i]
            res[i+n]=nums[i]
        return res


if __name__ == "__main__":
    s = Solution()
    res = s.getConcatenation([0, 1, 2, 2, 3, 0, 4, 2])
    print(res)
