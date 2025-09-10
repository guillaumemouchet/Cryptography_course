 
import time
import math
from tracemalloc import start

# Find the prime numbers of the type 2^k-1
# https://primes.utm.edu/mersenne/
def Exercice2(num):
    k = 2
    while(pow(2,k)-1 <= num):
        n = pow(2,k)-1 
        k+=1
        
        if(isprime(n)):
            print(n)
        


def isprime(num):
    if(num<2):
        return False
    for n in range(2,int(math.sqrt(num))+1):
        if num%n==0:
            return False
    return True

if __name__ == '__main__':
    num = 31
    print("All mersenne Prime numbers < ", num)
    Exercice2(num)