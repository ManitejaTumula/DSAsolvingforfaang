class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        best=float("inf")
        total=0
        left=0
        for right in range(len(nums)):
            total+=nums[right]
            while total >= target:
                best=min(best,right-left+1)
                total-=nums[left]
                left+=1
        return best if best!=float("inf") else 0


            


