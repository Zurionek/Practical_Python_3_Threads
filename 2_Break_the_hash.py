import hashlib
import itertools
import string

from docutils.nodes import target

#1 Password of max 8 digits in SHA256
# target_hash_1 = "ac3fbb3474801233a338e0f27af3477773ad8772d35c87f70d9489837babb35a"
# def crack_hash_bruteforce_1(target_hash):
#     for length in range(1, 9):
#         for candidate in itertools.product(string.digits, repeat=length):
#             candidate_str = ''.join(candidate)
#             candidate_hash = hashlib.sha256(candidate_str.encode()).hexdigest()
#             if candidate_hash == target_hash_1:
#                 return candidate_str
#     return None
#
# password_1 = crack_hash_bruteforce_1(target_hash_1)
# print(f"Password decoded: {password_1}")

#2 Password of max 5 lower letters in SHA1
# target_hash_2 = "4ea78d09f35f05ad59b2a682822efb06b236564c"
# def crack_hash_bruteforce_2(target_hash):
#     for length in range(1, 6):
#         for candidate in itertools.product(string.ascii_lowercase, repeat=length):
#             candidate_str = ''.join(candidate)
#             candidate_hash = hashlib.sha1(candidate_str.encode()).hexdigest()
#             if candidate_hash == target_hash_2:
#                 return candidate_str
#     return None
#
# password_2 = crack_hash_bruteforce_2(target_hash_2)
# print(f"Password decoded: {password_2}")

#3 Password of 3 uppercase letters and 4 digits
# target_hash_3 = "5aeac724d573198038d8b0a8b0542bc9"
# def crack_hash_bruteforce_3(target_hash):
#     for letters_part in itertools.product(string.ascii_uppercase, repeat=3):
#         for digits_part in itertools.product(string.digits, repeat=4):
#             candidate_str = ''.join(letters_part)  + ''.join(digits_part)
#             candidate_hash = hashlib.md5(candidate_str.encode()).hexdigest()
#             if candidate_hash == target_hash_3:
#                 return candidate_str
#     return None
#
# password_3 = crack_hash_bruteforce_3(target_hash_3)
# print(f"Password decoded: {password_3}")

#4 Password is on wordlist.txt
# with open("py10-day03-files/wordlist.txt") as f:
#     wordlist = [word.strip() for word in f.readlines()]
#
# target_hash_4 = \
#     "548568964fb078e3a030da81829aa18e88f93339bd1f480fc8fa795bb6bb95b87e9661eebea26e72163063d0bda11640"
#
# def crack_hash_bruteforce_4(target_hash):
#     for word in wordlist:
#         candidate = word
#         candidate_hash = hashlib.sha384(candidate.encode()).hexdigest()
#         if candidate_hash == target_hash_4:
#             return candidate
#     return None
#
# password_4 = crack_hash_bruteforce_4(target_hash_4)
# print(f"Password decoded: {password_4}")

#5 Password in form: word1+word2+2digits:
with open("py10-day03-files/wordlist.txt") as f:
     wordlist = [word.strip() for word in f.readlines()]

target_hash_5 = "e903d2c82106d626f4986799ce2b55a4"
def crack_hash_bruteforce_5(target_hash):
    for word in itertools.product(wordlist, repeat=2):
            for digits_part in itertools.product(string.digits, repeat=2):
                candidate_str = ''.join(word) + ''.join(digits_part)
                candidate_hash = hashlib.md5(candidate_str.encode()).hexdigest()
                if candidate_hash == target_hash_5:
                    return candidate_str
    return None

password_5 = crack_hash_bruteforce_5(target_hash_5)
print(f"Password decoded: {password_5}")




