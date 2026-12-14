# 1.1

'''x = 7
y = 9

z = 0
while y >= 1:
    if y % 2 == 1:
        z = z + x
    x = x + x
    y = y // 2
print(z)

# 1.3

def ostatnia(x):
    return x % 10

def skróć(x):
    return x // 10

def dopisz(x):
    return x * 10

def f(a, b):
    if b == 0:
        return 0
    k = ostatnia(b)
    w = f(a, skróć(b))
    w = dopisz(w)
    while k > 0:
        w = w + a
        k = k - 1
    return w
print(f(103, 104))
def f(n):
    p = 1
    q = n
    while p < q:
        s = (p + q) // 2
        if s * s * s < n:
            p = s + 1
        else:
            q = s

    return p

for n in range(1, 1000000):
    if f(n) == 10:
        print(n)

# 1.4
T = '-tropikalny'
n = 10
k = 5
S = [''] * (n + 1)

a = n // k
c = n - a
for i in range(1, n + 1):
    if i % k == 0:
        b = i // k
        S[n - a + b] = T[i]
    else:
        S[c] = T[i]
        c = c - 1
print(''.join(S))

# 1.5

A = [0, 1, 2, 3]
n = len(A) - 1
s = 5
B = [False] * (s + 1)
print(B)


def tura(k):
    for i in range(s, A[k] - 1, -1):
        if B[i - A[k]] == True and B[i] == False:
           B[i] = True

B[0] = True
for k in range(1, n + 1):
    tura(k)

print(B[s])
ile = 0
def Algo(n):
    global ile
    if n <= 2:
        return 1
    else:
        p = 1
        k = n
        while k - p > 1:
            s = (p + k) // 2
            ile += 1
            if s * s <= n:
                p = s
            else:
                k = s
        return p
T = [3, 5, 7, 8, 90, 13, 33, 37, 40, 43]
n = len(T) - 1
x = 43
ile_p, ile_k, ile_w = 0, 0, 0
def F(T, x):
    global ile_p, ile_k, ile_w
    p = 1
    k = n
    while p <= k:
        ile_w += 1
        s = (p + k) // 2
        print(s)
        if T[s] == x:
            return True
        else:
            if T[s] < x:
                p = s + 1
                ile_p += 1
            else:
                ile_k += 1
                k = s - 1
    return False
# 2.1
F(T, x)
print(f'{ile_p}, {ile_k}')

# 2.2
# T = list(range(0, 101))
print(ile_w)

# 2.3
print(F(T, x))

'''

# 3
n = 10

P = [0] * (n + 1)
S = [0] * (n + 1)

for i in range(1, n + 1):
    P[i] = 1
    S[i] = 0
for j in range(2, n + 1):
    if P[j] == 1:
        i = j * j
        while i <= n:
            P[i] = 0
            i = i + j
    S[j] = S[j - 1] + P[j]
print(P[1:])
print(S[1:])