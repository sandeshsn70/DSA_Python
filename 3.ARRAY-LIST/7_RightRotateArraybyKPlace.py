## Method 1
def RightRotate(nums,k):
    n = len(nums)
    k=k%n
    nums[:] = nums[n-k:]+nums[:n-k]
    return nums

nums = [2,5,6,9,1,0,-10,55,22,1]
print(RightRotate(nums,3)) 

## Method 2

def RightRotate(nums,k):
    n = len(nums)
    k=k%n
    temp = nums[-k:]
    if n <= 1 or k % n == 0:
        return
    for i in range(n-k-1,-1,-1):
        nums[i+k] = nums[i]
        i+=1
    nums[:k] = temp
    return nums
        
nums = [2,5,6,9,1,0,-10,55,22,1]
print(RightRotate(nums,3))  

## Method 3 (Using Reverse array concept)

def reverse(nums, left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

def rotate(nums, k):
    n = len(nums)
    k = k % n   
    reverse(nums, 0, n - 1)
    reverse(nums, 0, k - 1)
    reverse(nums, k, n - 1)

    return nums

nums = [2,5,6,9,1,0,-10,55,22,1]
print(rotate(nums,3)) 

## Method 4 (Bruteforce Solution)

def Right_Rotate(nums,k):
    n = len(nums)
    k=k%n
    for _ in range(0,k):
        e = nums.pop()
        nums.insert(0,e)
    return nums

nums = [2,5,6,9,1,0,-10,55,22,1]
print(Right_Rotate(nums,3)) 
