# INFINITE RECURSION(Generates Error)
"""
def greet():
    print("Sandesh")
    greet()
greet()   """

# Print Sandesh 4 times using Head recursion

count = 0
def func():
    global count
    if count == 4:
        return
    print("Sandesh")
    count += 1
    func()

func()

# Print Sandesh 4 times using Tail recursion

count = 0
def func():
    global count
    if count == 4:
        return
    count += 1
    func()
    print("Sandesh")

func()

# Recursion Using Parameters
# Print '15' for n times

def func(x,n):
    if n == 0:
        return
    print(x)
    func(x,n-1)
    
func(15,4)

# Print 1 to N using Head Recursion

def func(i,N):
    if i>N:
        return
    print(i)
    func(i+1,N)
    
func(1,10)

# Print 1 to N using Tail Recursion [BackTracking]

def func(n):
    if n == 0:
        return
    func(n-1)
    print(n)
func(4)

# Print N to 1 using Head Recursion

def func(n):
    if n==0:
        return
    print(n)
    func(n-1)

func(4)

# Print N to 1 using Tail Recursion

def func(i,n):
    if i>n:
        return
    func(i+1,n)
    print(i)
    
func(1,4)



