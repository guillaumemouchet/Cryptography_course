def direct(a,exp, m):
    return pow(a,exp,m)

# Complexity O(e), but ae kept within the limits of n
def modularExponent(a,exp,m):
    c = 1
    a = a % m
    while exp > 0:
        if(exp%2 == 1):
            c = (c*a)%m
        exp = exp >> 1 # shift donc division par 2
        a = (a**2)%m
    return c%m

def binary(a,exp,m):
    bin_exp = format(exp, 'b')
    c = 1
    i = 0
    for b in bin_exp:
        b = int(bin_exp[i]) # b = int(b)
        c = c* pow(pow(a,pow(2,i)),b, m)
        i = i+1
    return c % m
    
    '''
    a = 987654321
    m = 2038074743
    e = 1234567890000000000.
    a = 2
    m = 13
    e = 5
    '''
if __name__ == '__main__':
    a = 987654321
    m = 2038074743
    e = 123456789

    a = 2
    m = 13
    e = 5
    
    print(direct(a,e,m))
    print(modularExponent(a,e,m))
    print(binary(a,e,m))

    



    


