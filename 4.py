"""
- It is a six-digit number.
- The value is within the range given in your puzzle input.
- Two adjacent digits are the same (like 22 in 122345).
- Going from left to right, the digits never decrease; they only ever increase or stay the same (like 111123 or 135679).

Other than the range rule, the following are true:
- 111111 meets these criteria (double 11, never decreases).
- 223450 does not meet these criteria (decreasing pair of digits 50).
- 123789 does not meet these criteria (no double).

How many different passwords within the range given in your puzzle input meet these criteria?
"""

PART_TWO = False

def is_valid_password(password: int) -> bool:
	password_str = str(password)
	if len(password_str) != 6:
		return False
	
	has_double = False
	for i in range(5):
		if password_str[i] == password_str[i + 1] and (not PART_TWO or (i == 0 or password_str[i - 1] != password_str[i]) and (i == 4 or password_str[i + 2] != password_str[i])):
			has_double = True

		if password_str[i] > password_str[i + 1]:
				return False

	return has_double

count = 0
for v in range(254032,789860):
	if is_valid_password(v):
		count += 1

print("part one", count)

PART_TWO = True
count = 0
for v in range(254032,789860):
	if is_valid_password(v):
		count += 1
print("part two", count)