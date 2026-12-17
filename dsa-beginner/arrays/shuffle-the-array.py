class Solution(object):
    def shuffle(self, nums, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        r=n
        newArr=[]
        for l in range(n):
            newArr.append(nums[l])
            newArr.append(nums[r])
            r+=1
        return newArr

    # 2 pointer
    def shuffle2(self, nums, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        x=0
        y=n
        newArr=[0]*(2*n)
        for i in range(0,2*n,2):
            newArr[i]=nums[x]
            newArr[i+1]=nums[y]
            x+=1
            y+=1

        return newArr

"""
n=4
1 -> 4
3 -> 5

"""
if __name__ == "__main__":
    s = Solution()
    res = s.shuffle2([2,5,1,3,4,7],3)
    print(res)
