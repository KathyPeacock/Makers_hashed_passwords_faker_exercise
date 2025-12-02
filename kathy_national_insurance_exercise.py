
# 2 letters (prefix) - but certain letters can't be at the start/end
# 6 digits
# 1 letter (suffix)

# Specific rules about which letters are allowed. 
# The first letter can't be D, F, I, Q, U, or V. 
# The second letter can't be D, F, I, O, Q, U, or V. 
# The suffix letter can be A, B, C, or D.
# First two letters cannot be BG, GB, NK, NT, TN, ZZ

# Generate 1000 random, valid National Insurance Numbers
# Write them to a text file
# Mix both formats (with and without spaces)

import random

first_letters = [char for char in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if char not in 'DFIQUV']
second_letters = [char for char in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if char not in 'DFIQUOV']
suffix_letters = ['A', 'B', 'C', 'D']
forbidden_pairs = ['BG', 'GB', 'NK', 'NT', 'TN', 'ZZ']

national_insurance_numbers = []

for x in range(1000):
    while True:
        first_letter = random.choice(first_letters)
        second_letter = random.choice(second_letters)
        prefix = first_letter + second_letter
    
        if prefix not in forbidden_pairs:
            break
    
    suffix_letter = random.choice(suffix_letters)

    digits = ''.join([str(random.randint(0, 9)) for _ in range(6)])
    if random.choice([True, False]):
        ni_number = f"{first_letter}{second_letter} {digits[0:2]} {digits[2:4]} {digits[4:6]} {suffix_letter}"
    else:
        ni_number = f"{first_letter}{second_letter}{digits}{suffix_letter}"


    national_insurance_numbers.append(ni_number)


# Write to file

with open('national_insurance_numbers.txt', 'w') as file:
    for x in national_insurance_numbers:
        file.write(x + '\n')

print(f"Generated {len(national_insurance_numbers)} National Insurance Numbers")