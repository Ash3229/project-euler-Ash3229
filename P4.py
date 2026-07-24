nums = []
import math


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


def Factors(num):  
    factors = []  
    for i in range(100, 999):  
        if num % i == 0:  
            factors.append(i)  
    return factors    


for i in range(100*100,999*999 +1):
    if str(i)[:] ==str(i)[::-1]:
        nums+= [i]



nums.sort(key=None, reverse=True)
for i in nums:
    for j in range(100,1000):
        #print(i,j,i%j)
        if i%j ==0 and len(str(j)) ==3 and len(str(int(i/j))) ==3:
            print(i/j,j,i)
            break
##
##for i in facs:
##    if len(str(i)[-1]) ==3 and len(str(i)[-2]) ==3 and i[-1]*i[-2] <= 999*999:
##        print(i[-1]*i[-2])
##        break
##    

