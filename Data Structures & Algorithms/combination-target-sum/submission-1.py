class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        n = len(nums)
        res = []
        def recursivefun(i, mylist,s):

            if s == target:
                res.append(mylist.copy())
                return
            if i >= n or s > target:
                return
            
            s += nums[i]
            mylist.append(nums[i])
            recursivefun(i, mylist, s)
            s -= nums[i]
            mylist.pop()
            recursivefun(i+ 1, mylist, s)
        

        recursivefun(0, [], 0)

        return res








        
        