import re

text = "abcXYZ123"

print(re.findall(r"[a-z]+", text))  # маленькие буквы
print(re.findall(r"[A-Z]+", text))  # большие буквы
print(re.findall(r"[0-9]+", text))  # цифры