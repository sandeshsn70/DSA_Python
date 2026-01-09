nums = [3,2,5,6,9,7,6,3,2,1]

def func(nums,left,right):
    if left >= right:
        return nums
    nums[left], nums[right] = nums[right], nums[left]
    return func(nums, left+1, right-1)

print(func(nums,0,9))