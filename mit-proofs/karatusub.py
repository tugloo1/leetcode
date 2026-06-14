import math

# def alg(t):
#     return 10*(2**(t))* (1-(1.5)**(t))/(1-1.5) + 3**(t)

def alg(n):
    t = math.log2(n)
    return 10*(n)* (1-(1.5)**(t))/(1-1.5) + 3**(t)


a = {0: 0, 1: 1}
a[2] = 3*a[1] + 10*2
a[3] = 3*a[2] + 10*3
a[4] = 3*a[2] + 10*4
print(a)


# print(alg(0))
print(alg(1))
print(alg(2))
print(alg(4))
