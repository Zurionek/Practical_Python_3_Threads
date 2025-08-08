import itertools
import string
import zlib

def break_crc32(max_len = 7):
    digits = string.digits
    lower_letters = string.ascii_lowercase

    crc_digits_pass = {}

    for l in range(1,max_len + 1):
        for combo in itertools.product(digits, repeat = l):
            password = ''.join(combo)
            crc_value = zlib.crc32(password.encode())
            crc_digits_pass[crc_value] = password

    for l in range(1,max_len + 1):
        for combo in itertools.product(lower_letters, repeat = l):
            password = ''.join(combo)
            crc_value = zlib.crc32(password.encode())
            if crc_value in crc_digits_pass:
                digit_password = crc_digits_pass[crc_value]
                return digit_password, password, crc_value
    return None, None, None

digits_pwd, letters_pwd, crc_value = break_crc32()

if digits_pwd and letters_pwd:
    print(f"Digits password: {digits_pwd}")
    print(f"Letters password: {letters_pwd}")
    print(f"CRC32 value: {crc_value}")
    print(f"CRC32 for digits password: {zlib.crc32(digits_pwd.encode())}")
    print(f"CRC32 for letters password: {zlib.crc32(letters_pwd.encode())}")
else:
    print("There is no match in given password length")







