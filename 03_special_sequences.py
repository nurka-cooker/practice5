import re

text = "Hello 123 _test"

print(re.findall(r"\d+", text))  # \d = цифры
print(re.findall(r"\w+", text))  # \w = буквы + цифры + _
print(re.findall(r"\s", text))   # \s = пробел