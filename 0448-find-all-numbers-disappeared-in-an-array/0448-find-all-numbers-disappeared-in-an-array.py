class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        a=set()
        for i in nums:
            if i not in a:
                a.add(i)
        k=[]        
        for i in range(1,len(nums)+1):
            if i not in a:
                k.append(i)
        return k
        