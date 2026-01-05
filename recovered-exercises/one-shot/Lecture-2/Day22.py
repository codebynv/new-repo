str1 = "This is string we are creating in python"   # valid
print(str1)

# ❌ Invalid string example (multi-line with double-quote)
# str9 = " this is string
# we are creating in python "

# ✔ Correct ways to handle multi-line text:

# 👉 Method 1: Use triple quotes
str10 = """this is string
we are creating in python"""
print(str10)

# 👉 Method 2: Use escape sequence '\n' for new line
str11 = "this is string\nwe are creating in python"
print(str11)




