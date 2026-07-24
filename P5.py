import math


def isPrime(num):  
    denominator = math.ceil(math.sqrt(num))  
    for i in range(2, denominator):  
        if num % i == 0:  
            return False  
    return True  
    
def primeFactors(num):  
    factors = []  
    for i in range(2, num+1):  
        if num % i == 0 and isPrime(i):  
            factors.append(i)  
    return factors    


pflist = []

for i in range(1,21):
    print(i, primeFactors(i))
    
    pflist.append(primeFactors(i))
ls = []
for i in pflist:
    ls+=i

