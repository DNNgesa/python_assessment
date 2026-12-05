import re

text = "The quick brown fox jumps over the lazy dog"
pattern = r"quick.*fox"
match = re.search(pattern, text)
if match:
    print("Pattern found!")

text = "My phone number is 123-456-7890"
pattern = r"\d{3}-\d{3}-\d{4}"
phone_number = re.findall(pattern, text)
print(phone_number)  # ['123-456-7890']

text = "Hello, World!"
pattern = r"World"
new_text = re.sub(pattern, "Python", text)
print(new_text)  # "Hello, Python!"

text = "apple,banana,cherry,date"
pattern = r","
fruits = re.split(pattern, text)
print(fruits)  # ['apple', 'banana', 'cherry', 'date']

def is_valid_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None

print(is_valid_email("user@example.com"))  # True
print(is_valid_email("invalid-email"))  # False