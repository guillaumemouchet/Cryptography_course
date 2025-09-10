 
import time
import math
from cv2 import log
import matplotlib.pyplot as plt
from tracemalloc import start

from numpy import number

def CountPrime(num):
    # 1.  Creating a list of integer from 1 to num
    prime = [True for i in range(num+1)]
    # 2. Let p = 2
    p = 2
    number_primes = 0
    while (p * p <= num):#4. find the smallest number in the list greater than p?          while (p <= num):
        # 3. Eliminate the multiple of p
        for i in range(p*p, num+1, p):
            prime[i] = False    
        p += 1

    # 5. the not false number are the primes
    for p in range(2, num+1):
        if prime[p]:
            number_primes+=1
    
    return number_primes


def Exercice3(num):
    list = []
    list2 = []
    for i in range(2,num):
        number = CountPrime(i)
        PNT = i/math.log(i)
        #print("CountPrime = {:d} \t PNT= {:f}".format(number, PNT ))
        list.append(number)
        list2.append(PNT)

    plt.plot(list,'b.')
    plt.plot(list2, 'r.')
    plt.show()
    
           
if __name__ == '__main__':
    num = 10000
    Exercice3(num)