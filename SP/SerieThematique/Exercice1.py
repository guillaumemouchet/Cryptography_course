 
import time
import math
from tracemalloc import start
def Exercice1(num):
    # 1.  Creating a list of integer from 1 to num
    prime = [True for i in range(num+1)]
    # 2. Let p = 2
    p = 2

    number_primes = 0
    start_time = time.time()
    while (p * p <= num):#4. find the smallest number in the list greater than p?          while (p <= num):
        # 3. Eliminate the multiple of p
        for i in range(p*p, num+1, p):
            prime[i] = False    
        p += 1
    print("Timer : ", time.time()-start_time)

    # 5. the not false number are the primes
    for p in range(2, num+1):
        if prime[p]:
            number_primes+=1
            print(p)
    print("number of prime numbers : ", number_primes)



if __name__ == '__main__':
    num = 31
    Exercice1(num)