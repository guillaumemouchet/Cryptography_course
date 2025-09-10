# A) What is a primitive root? 
# Une racine primitive modulo n est tout les nombres coprime à n

# L'élément primitif de p est un membre du groupe de p qui donne tout les autres memebre
# Dans le cas de de 7 on a les éléments primitifs 3 et 5

# GF(7) = {0,1,2,3, p-1} mais on a besoin que entre 1 et p-1
#def GF(num):
   # listNum = []
    
    #for i in range(1,num-1):
    #    listNum.append(i)
    #return listNum

import matplotlib.pyplot as plt

def gcd(a,b):
    while b != 0:
        a, b = b, a % b
    return a

def phi(n):
    amount = 0        
    for k in range(1, n + 1):
        if gcd(n, k) == 1:
            amount += 1
    return amount

# B) Nombre d’élément primitif ϕ (ϕ (p) )
def Exercice1(num):
    list = []
    for i in range(0,num+1):
        list.append(phi(phi(i)))

    plt.plot(list,'b.')
    plt.show()

if __name__ == '__main__':
    num = 7
    Exercice1(num)