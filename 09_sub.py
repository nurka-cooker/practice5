import re

text = "My number is 123"

# заменяем цифры
result = re.sub(r"\d+", "XXX", text)  # \d = цифры

print(result)