def extended_gcd(a, b):
    if a == 0:
        return (b, 0, 1)
    else:
        gcd, y, x = extended_gcd(b % a, a)
        return (gcd, x - (b // a) * y, y)

def modinv(a, m):
    gcd, x, y = extended_gcd(a, m)
    #Work only if its coprime
    if gcd == 1:
        return x % m
    else:
        return ('modular inverse does not exist')

if __name__ == '__main__':
    num = 3
    list = [i for i in range(2017,2029)]
    for i in list:
        print("For the number",num,"and the mod", i)
        print("--->",modinv(num,i ))


