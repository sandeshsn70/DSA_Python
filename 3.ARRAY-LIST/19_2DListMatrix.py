## 2D List/Matrix

def UpperTriangle(nums):
    rows =len(nums)
    cols=len(nums[0])
    for i in range(0,rows):
        for j in range(0,cols):
            if j>=i:
                print(nums[i][j],end=" ")
        print()
        
def LowerTriangle(nums):
    rows =len(nums)
    cols=len(nums[0])
    for i in range(0,rows):
        for j in range(0,cols):
            if j<=i:
                print(nums[i][j],end=" ")
        print()
        
def Diagonal(nums):
    rows =len(nums)
    cols=len(nums[0])
    for i in range(0,rows):
        for j in range(0,cols):
            if j==i:
                print(nums[i][j],end=" ")
        print()
        
def Transpose(nums):
    rows =len(nums)
    cols=len(nums[0])
    result = [[0]*rows for _ in range(cols)]
    for i in range(0,rows):
        for j in range(0,cols):
            result[j][i]=nums[i][j]
    return result
    
nums=[[1,2,3],[4,5,6],[7,8,9]]
UpperTriangle(nums)
LowerTriangle(nums)
Diagonal(nums)
print(Transpose(nums))