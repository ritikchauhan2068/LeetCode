class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()

        n,m=0,len(nums)-1
        mov=0
        while n<m:
            mov+=nums[m]-nums[n]
            n+=1
            m-=1
        return mov
        