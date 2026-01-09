# Functional Recursion

def func(sum,i,n):
    if i>n:
        print(sum)
        return
    func(sum+i,i+1,n)

func(0,1,5)


# Functional Recursion

def function(n):
    if n == 1:
        return 1
    return n + function(n-1)
    
print(function(10))