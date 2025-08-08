import itertools

with open("py10-day03-files/wordlist.txt") as f:
    wordlist = f.readlines()

for word in wordlist:
    candidate = word.strip()
    print(candidate)

#wordlist extract with special character
with open("py10-day03-files/wordlist.txt") as f:
    wordlist = [word.strip() for word in f.readlines()]

SPECIAL = "-_."
for candidate in itertools.product(wordlist,SPECIAL,wordlist):
    candidate = ''.join(candidate)
    print(candidate)