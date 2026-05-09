# ==============================
# DAY 11: ASSIGNMENT OPERATORS
# ==============================

num = 10
print("Initial value of num =", num)
print("\n")

# ------------------------------
# 1. Simple Assignment (=)
# ------------------------------
num = 20
print("num = 20  ->", num)

# Reset for next examples
num = 10
print("num = 10 ->",num)

# ------------------------------
# 2. Add & Assign (+=)
# ------------------------------
num += 5      # num = num + 5
print("num += 5  ->", num)

# ------------------------------
# 3. Subtract & Assign (-=)
# ------------------------------
num -= 3      # num = num - 3
print("num -= 3  ->", num)

# ------------------------------
# 4. Multiply & Assign (*=)
# ------------------------------
num *= 4      # num = num * 4
print("num *= 4  ->", num)

# ------------------------------
# 5. Divide & Assign (/=)
# ------------------------------
num /= 2      # num = num / 2 (result will be float)
print("num /= 2  ->", num)

# ------------------------------
# 6. Modulus & Assign (%=)
# ------------------------------
num %= 3      # num = num % 3
print("num %= 3 ->", num)

# Reset value
num = 10

# ------------------------------
# 7. Floor Divide & Assign (//=)
# ------------------------------
num //= 3     # num = num // 3
print("num //= 3 ->", num)

# Reset value
num = 2
print("num is -> ",num)

# ------------------------------
# 8. Exponent & Assign (**=)
# ------------------------------
num **= 5     # num = num ** 5
print("num **= 5 ->", num)

# ==============================
# IMPORTANT POINTS:
# ==============================
# 1. Assignment operators modify the existing variable value.
# 2. num += 5 means num = num + 5 (same variable updated)
# 3. /= always gives float result.
# 4. **= is used for power operations.
# 5. Assignment operators make code shorter and cleaner.
