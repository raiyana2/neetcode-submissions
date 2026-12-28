class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l, r = 0, len(nums)-1

        while l <= r:

            mid = (l+r)//2

            if nums[mid] == target:
                return mid

            if nums[l] <= nums[mid]:  #left half sorted (for single element sorted halv we did <=)
                if target < nums[mid] and target >= nums[l]:  # target could be at nums[l] so we need =
                    r = mid -1

                else:
                    l = mid + 1    




            else: #right half sorted
                if target>nums[mid] and target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid -1 

        return -1        


        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
