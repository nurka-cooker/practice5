import re

text = "123abc"

result = re.match(r"\d+", text)  # только начало строки

print(result.group())