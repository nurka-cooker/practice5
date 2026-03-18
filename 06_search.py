import re

text = "abc 123 def"

result = re.search(r"\d+", text)  # первое число

print(result.group())