## Optimal solution

def Check(nums):
    n = len(nums)
    for i in range(0,n-1):
        if nums[i] > nums[i+1]:
            return False
    return True

nums1 = [10,20,30,40,45,50]
print(Check(nums1))

nums2 = [20,10,20,30,40,45,50]
print(Check(nums2))