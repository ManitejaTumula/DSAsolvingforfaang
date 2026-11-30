class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        count=0
        sub_sum=0
        prefix_map={0:-1}
        for i, num in enumerate(nums):
            sub_sum += -1 if num == 0 else 1
            if sub_sum in prefix_map:
                count = max(count, i-prefix_map[sub_sum])
            else:
                prefix_map[sub_sum] = i
        return count

        