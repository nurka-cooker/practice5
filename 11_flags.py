import re

text = "hello HELLO"

# игнор регистра
print(re.findall(r"hello", text, re.IGNORECASE))

# много строк
text2 = "abc\n123"
print(re.findall(r"^\d+", text2, re.MULTILINE))