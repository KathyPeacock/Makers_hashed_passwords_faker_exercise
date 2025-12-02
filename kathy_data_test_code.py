
from password_handler import hide_password, check_password

# scope: 4-character passwords made up of lower case letters or numbers
# so this code must generate all possible 4-character combos

# test = hide_password("test")
# print(test)
result = hide_password("aaaa")
print(result)
print(type(result))

# using ASCII codes...
alphabet_lower = list(map(chr, range(97, 123)))
digits = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
allowed_chars = alphabet_lower + digits
stolen_hash = b'$\xed\xb8v\x10\x1f\xe2\xa6\xc2\x0f\xaf[\x98|\xc7\x84l\xe1H\x02"\xed\xbf\xde\xd7>/;.\x9bI\xdf'
count = 0


for c1 in allowed_chars:
    for c2 in allowed_chars:
        for c3 in allowed_chars:
            for c4 in allowed_chars:
                password_guess = c1 + c2 + c3 + c4
                count += 1
                # Test type for debugging
                # print(f"Testing: {password_guess}, type: {type(password_guess)}")
                hashed_guess = hide_password(password_guess)
                if check_password(stolen_hash, password_guess):
                    print(f"Password is: {password_guess}")
                    print(f"After {count} passwords")
                    break
                
print(f"Total passwords tested: {count}")


