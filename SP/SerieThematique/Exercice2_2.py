 
import time
import math
from tracemalloc import start

def Exercice3(num):
    # 1.  Creating a list of integer from 1 to num
    prime = [True for i in range(num+1)]
    # 2. Let p = 2
    p = 2

    while (p * p <= num):#4. find the smallest number in the list greater than p?          while (p <= num):
        # 3. Eliminate the multiple of p
        for i in range(p*p, num+1, p):
            prime[i] = False    
        p += 1

    # 5. Starting at 2
    for p in range(2, num):
        if prime[p] and prime[p+2]:
            print("twins: {:d} {:d} ".format(p,p+2))
           


def isprime(num):
    if(num<2):
        return False
    for n in range(2,int(math.sqrt(num))+1):
        if num%n==0:
            return False
    return True


if __name__ == '__main__':
    num = 31
    Exercice3(num)