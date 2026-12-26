S = [12, 5, 6, 11, 9, 0, 10, 13,
     3, 14, 15, 8, 4, 7, 1, 2]

def anf(S, i):
    c = [(s >> i) & 1 for s in S]
    for j in range(4):
        for m in range(16):
            if m & (1 << j):
                c[m] ^= c[m ^ (1 << j)]
    return [m for m in range(16) if c[m]]

for i in range(4):
    masks = anf(S, i)
    print(i, masks, max(m.bit_count() for m in masks),
          len(masks))

D = [[0] * 16 for _ in range(16)]
for a in range(1, 16):
    for x in range(16):
        D[a][S[x] ^ S[x ^ a]] += 1
print('Обратная таблица:', ' '.join(f'{S.index(y):X}' for y in range(16)))
print('DDT')
print('a/b  ' + ' '.join(f'{b:X}' for b in range(16)))
for a in range(1, 16):
    print(f'{a:X}    ' + ' '.join(map(str, D[a])))
print('Максимум DDT:', max(max(row) for row in D[1:]))
print('Пары для D(F,F):', [(x, x ^ 15) for x in range(16)
                           if S[x] ^ S[x ^ 15] == 15])

def nonlinear(S, i):
    def distance(m, c):
        return sum(((S[x] >> i) & 1) !=
                   (((x & m).bit_count() & 1) ^ c)
                   for x in range(16))
    return min((distance(m, c), m, c)
               for m in range(16) for c in range(2))

for i in range(4):
    print(i, nonlinear(S, i))

L = [[(s >> i) & 1 for s in S] for i in range(4)]
result = [sum(L[i][x] << i for i in range(4))
          for x in range(16)]
assert result == S
print(result)
for i, bits in enumerate(L):
    print(f'y{i}:', ''.join(map(str, bits)))
