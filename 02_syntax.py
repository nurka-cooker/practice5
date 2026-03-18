import re

text = "abc123"

# . = любой символ
print(re.findall(r"a.c", text))

# * = 0 или больше
print(re.findall(r"\d*", text))  # \d = цифры

# + = 1 или больше
print(re.findall(r"\d+", text))

# ^ = начало строки
print(re.findall(r"^abc", text))

# $ = конец строки
print(re.findall(r"123$", text))