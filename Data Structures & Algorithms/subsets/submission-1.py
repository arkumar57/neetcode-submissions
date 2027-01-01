class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        res = []

        n = len(nums)
        def recursivefun(i, mylist):

            if i >= n:

                res.append(mylist.copy())

                return
            
            mylist.append(nums[i])

            recursivefun(i + 1, mylist)

            mylist.pop()
            
            recursivefun(i + 1, mylist)

        recursivefun(0, [])

        return res
        