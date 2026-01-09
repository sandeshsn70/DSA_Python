## Method 1

def BubbleSort(nums):
    n = len(nums)
    for i in range(n-2,-1,-1):
        for j in range(0,i+1):
            if nums[j] > nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
    return nums
                
nums = [2,1,5,6,3,4,8]
print(BubbleSort(nums))

## Method 2

def bubble_sort(list):
    num = list
    for i in range(len(num)):
        for j in range(1,len(num)-i):
            if num[j] < num[j-1]:
                num[j],num[j-1]=num[j-1],num[j]
    print(num)
bubble_sort([5,4,3,2,1])

## Method 3

def bubble_sort(nums):
    n = len(nums)
    for i in range(n):
        for j in range(0, n - i - 1):   # last i elements already sorted
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums

nums = [2, 1, 5, 6, 3, 4, 8]
print(bubble_sort(nums))