# Bezout == Extended Euclid Algorithm slide 31 du cours
def bezout(a,b):
    # gcd(a,b) = old_r = a*old_s + b*old_t

    s = 0
    old_s = 1
    t = 1
    old_t = 0
    r = a*s + b*t # same as r = b
    old_r = a*old_s + b*old_t # same as r = a
    while(r !=0):
        quotient = int(old_r/r)
        old_r, r = r, (old_r - quotient * r)
        old_s, s = s, (old_s - quotient * s)
        old_t, t = t, (old_t - quotient * t)
    print("Bézout coefficients:", (old_s, old_t))
    print("greatest common divisor:", old_r)

if __name__ == '__main__':
    num = 46
    num2 = 240
    bezout(num, num2)


