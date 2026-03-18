import re

text = "abc 123 def 456"

numbers = re.findall(r"\d+", text)  # все числа

print(numbers)