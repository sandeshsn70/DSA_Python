print("=========Method 1 =========")
n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]

hash_list = [0]*11

for num in n:
    hash_list[num] += 1
    
for x in m:
    if x<1 or x>10:
        print(x,":",0)
    else:
        print(x,":",hash_list[num])  
        
print("=========Method 2 (Using Dictionary) =========")

n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]

hash_list = {}

for i in range(0,len(n)):
    hash_list[n[i]] = hash_list.get(n[i],0)+1
    
for x in m:
    print(x,":",hash_list.get(x,0))