class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l=0
        c=0
        m=float('inf')
        
        for r in range(len(nums)):
            c+=nums[r]

            while(c>=target):
                if(r-l+1<m):
                    m=r-l+1
                c-=nums[l]
                l+=1
        if m!=float('inf'):
            return m
        else:
            return 0           