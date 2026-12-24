class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = {}
        for i, v in enumerate(nums):
            compliment = target - v
            if compliment in result:
                return [result[compliment],i]
            result[v] = i
        