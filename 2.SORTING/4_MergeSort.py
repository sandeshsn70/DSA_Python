## Merge Two Sorted Arrays

def MergeArray(left,right):
    result = []
    i,j = 0,0
    n,m = len(left), len(right)
    
    while i<n and j<m:
        if left[i] <= right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
            
    if i<n:
        while i<n:
            result.append(left[i])
            i+=1
            
    if j<m:
        while j<m:
            result.append(right[j])
            j+=1
    return result

## MergeSort

def MergeSort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left_half = arr[:mid]
    right_half = arr[mid:]
    left = MergeSort(left_half)
    right = MergeSort(right_half)
    return MergeArray(left,right)

arr = [2,1,5,6,8,9,3,4]
print(MergeSort(arr))