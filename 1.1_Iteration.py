import itertools

#Find all combinations of 3 letters taken from provided string
CHARSET = "ABCDEF"

#Solution1
print("Solution_1:")
for a in CHARSET:
    for b in CHARSET:
        for c in CHARSET:
            candidate = a + b + c
            print(candidate)

#Solution2
print("Solution_2:")
for candidate in itertools.product(CHARSET, repeat = 3):
    candidate = ''.join(candidate)
    print(candidate)