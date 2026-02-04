# Simple Password Generator
import random
import string

def generate_password(length=12, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
	characters = ''
	if use_upper:
		characters += string.ascii_uppercase
	if use_lower:
		characters += string.ascii_lowercase
	if use_digits:
		characters += string.digits
	if use_symbols:
		characters += string.punctuation
	if not characters:
		raise ValueError("At least one character set must be selected.")
	password = ''.join(random.choice(characters) for _ in range(length))
	return password

def get_bool_input(prompt, default=True):
	while True:
		val = input(f"{prompt} [{'Y/n' if default else 'y/N'}]: ").strip().lower()
		if val == '':
			return default
		if val in ['y', 'yes']:
			return True
		if val in ['n', 'no']:
			return False
		print("Please enter 'y' or 'n'.")

if __name__ == "__main__":
	print("--- Password Generator ---")
	while True:
		try:
			length = int(input("Enter password length (default 12): ") or 12)
			if length < 4:
				print("Password length should be at least 4.")
				continue
		except ValueError:
			print("Invalid input. Using default length 12.")
			length = 12
		use_upper = get_bool_input("Include uppercase letters?", True)
		use_lower = get_bool_input("Include lowercase letters?", True)
		use_digits = get_bool_input("Include digits?", True)
		use_symbols = get_bool_input("Include symbols?", True)
		try:
			password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
			print("Generated password:", password)
		except ValueError as e:
			print(e)
			continue
		again = get_bool_input("Generate another password?", False)
		if not again:
			break
