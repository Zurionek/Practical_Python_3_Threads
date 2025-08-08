#Different approach to iteration over charset
CHARSET = "ABCDEF"
k= len(CHARSET)
N = 3 #amout of characters in 'password'

for i in range(0, k**N):
    v = i
    candidate = []
    for j in range(N):
        candidate.append(CHARSET[v % k])
        v //= k

    candidate = ''.join(candidate[::-1])
    print(candidate)
