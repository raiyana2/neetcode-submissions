class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r= len(nums)-1

        while l<=r:
            mid = (l+r)//2

            if nums[mid] == target:
                return mid

            # say target= 6 [6,1,2,3,4,5]
            if nums[mid] > nums[r]:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1





        return -1

        # [5,6,1,2,3,4]
        # [3,4,5,6,1,2]

            

        