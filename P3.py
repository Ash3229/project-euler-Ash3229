import math
import time


def isPrime(num):  
    denominator = math.ceil(math.sqrt(num))  
    for i in range(2, denominator):  
        if num % i == 0:  
            return False  
    return True  
    
def primeFactors(num):  
    factors = []  
    for i in range(2, math.ceil(math.sqrt(num))):  
        if num % i == 0 and isPrime(i):  
            factors.append(i)  
    return factors    

                
        


start = time.perf_counter()

F = 600851475143 


##nums = [i for i in range(2,math.ceil(math.sqrt(F)))]
##
##pfs = []
##
##for i in nums:
##    
##    if F%i == 0:
##        pfs+=[i]
##    
##        
##        for j in nums:
##            
##            if j%i==0:
##                nums.remove(j)


print(primeFactors(F))
end = time.perf_counter()

print(end - start)



        
