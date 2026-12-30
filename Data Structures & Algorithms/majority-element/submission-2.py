class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        mymap = {}

        n = len(nums)
        for num in nums:

            if num in mymap:

                mymap[num] += 1

                if mymap[num] > n/2:

                    return num
            
            else:

                mymap[num] = 1

        
        