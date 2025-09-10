import math
# inspired from https://www.geeksforgeeks.org/find-abm-large/

# We are going to search (a) mod m once for a large "a"
# The string help to not have overflows on the a
def SearchModA(s, n):
    number = 0
 
    # Convert string to int
    for i in range(len(s)):
        number = (number*10 + int(s[i]))
        number = number % n
 
    return number
 
# Once we found a%m we multiply b-1 time and do the mod of it
# Doing the mod of z^(b^k) so we are searching mod of z (b^k)-1 time 
def SearchModAPowB(z, b, k, n):
 
    # Find a%m   
    value = SearchModA(z, n)  
    mul = value
    
    for i in range(1,pow(b,k)):
        value = (value*mul) % n
         
    return value
 
def SearchModAPowMul(z, list, n):
    list.reverse()
    a0 = list.pop()
    value = SearchModA(z, n)  
    mul = value
    while(list):
        # Find a%m  
        a1 = list.pop()
        for i in range(1,pow(a0,a1)):
            value = (value*mul) % n
        a0 = a1
    return value
 
# Driver program to run the case
z = "5758435984375439875439"
list = [3,2]
n = 7
print(SearchModAPowMul(z,list, n))
print(SearchModAPowB(z,3,2,n))
