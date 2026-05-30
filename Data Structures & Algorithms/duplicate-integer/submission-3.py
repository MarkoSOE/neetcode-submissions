class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dictionary = dict()
        for i in range(len(nums)):
            if(dictionary.get(nums[i])):
                return True
            dictionary[nums[i]] = 1
        return False
            
        