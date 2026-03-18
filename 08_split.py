import re

text = "apple,banana;orange"

result = re.split(r"[,;]", text)  # делим по , и ;

print(result)