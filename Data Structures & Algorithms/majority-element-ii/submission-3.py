class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:

        if len(nums) == 1 or len(nums) == 2:

            return list(nums)
        

        n = len(nums)

        mymap = {}
        mylist = []

        for num in nums:

            if num in mymap:

                mymap[num] += 1

                if mymap[num] > n/3 and num not in mylist:
                    mylist.append(num)
            
            else:
                mymap[num] = 1
        

        return mylist