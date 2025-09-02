import os

for k, v in os.environ.items():
    if "GOOGLE" in k:
        print(k, "=", v)


with open(r"C:\Users\OM\Desktop\langchain model\.env", "r") as f:
    print(repr(f.read()))
