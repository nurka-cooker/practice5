import re

text = "111 22 3"

print(re.findall(r"\d{2}", text))    # ровно 2 цифры
print(re.findall(r"\d{2,}", text))   # минимум 2
print(re.findall(r"\d{1,2}", text))  # от 1 до 2