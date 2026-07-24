fibs = [1,2]

while True:
    fibs+= [fibs[-1] + fibs[-2]]
    
    if (fibs[-1] + fibs[-2])>4000000:
        break

s = 0
for i in fibs:
    if i%2 ==0:
        s+=i
print(fibs,s)
    
    
