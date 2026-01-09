def Merge(nums1,nums2):
    n = len(nums1)
    m = len(nums2) 
    result=[]
    i,j = 0,0
    
    while i<n and j<m:
        if nums1[i]<nums2[j]:
            if len(result) == 0 or result[-1] != nums1[i]:
                result.append(nums1[i])
            i+=1
            
        else:
            if len(result) == 0 or result[-1] != nums2[j]:
                result.append(nums2[j])
            j+=1
            
    while i<n:
        if len(result) == 0 or result[-1] != nums1[i]:
                result.append(nums1[i])
        i+=1
                
    while j<m:
        if len(result) == 0 or result[-1] != nums2[j]:
                result.append(nums2[j])
        j+=1
    return result
        
nums1 = [10,20,30,40,45,50]
nums2 = [10,20,35,42,45,51]

print(Merge(nums1, nums2))
