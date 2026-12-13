def Function_check(a):
    if a % 2 == 0:
        return False
    
    
    for i in range(2, a):
        if a % i == 0:
            return False
        
        return True


print(Function_check(7))
print(Function_check(10))