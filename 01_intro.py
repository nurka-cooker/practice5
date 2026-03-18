import re

text = "Hello 123"

# ищем число
result = re.search(r"\d+", text)  # \d = цифры

print(result.group())  # 123