class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #Solution 2 for practise
        res = []                                        
        #edge case for empty list
        if not nums:
            return []

        #Sorting array in ascending order to make getting rid of duplicates easier
        nums.sort()
        
        #index and value for every num
        for i,a in enumerate(nums):
            #duplicate detected behind, continue
            if i > 0 and a == nums[i - 1]:
                continue

            l,r = i + 1, len(nums) - 1
            while l < r:
                threeSum = a + nums[l] + nums[r]
                
                #If greater than zero, we are too big and reduce by shifting r pointer
                if threeSum > 0:
                    r -=1
                
                #If less than zero, we are too small and need bigger number so we shift l towards left
                elif threeSum < 0:
                    l += 1
                    
                #We have found result, store result
                else:
                    res.append([a,nums[l],nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1

        return res


                