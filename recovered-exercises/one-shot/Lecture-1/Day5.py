# Numeric Types (data type kaya kaya chhe )
x_int = 10            # int
y_float = 3.14        # float

# Sequence Types
name1 = "Nirav"        # str         all are correct single,double and triiple qoute 
name2 = 'bhavi'
name3 = '''kc '''
print ("name1 :",name1)
print ("name2 :",name2)
print ("name3 :",name3)



numbers_list = [1, 2, 3, 4]   # list
numbers_tuple = (5, 6, 7, 8)  # tuple

# Mapping Type
person = {"name1": "Nirav", "age": 22}  # dict

# Set Types
numbers_set = {1, 2, 3, 4}             # set
frozen_numbers = frozenset([5, 6, 7])  # frozenset

# Boolean Type
is_student = True    # bool  (true and flase ) age = 23 (int type variable )and old = false (boolean type variable)

# None Type
nothing = None       # NoneType         (kuch  bhi store karana nai cahhte  even data type type karavta none data type avshe )

# Printing types
print("x_int:", type(x_int))
print("y_float:", type(y_float))
print("name:", type(name1))
print("numbers_list:", type(numbers_list))
print("numbers_tuple:", type(numbers_tuple))
print("person:", type(person))
print("numbers_set:", type(numbers_set))
print("frozen_numbers:", type(frozen_numbers))
print("is_student:", type(is_student))
print("nothing:", type(nothing))






z_complex = 2 + 3j    # complex
print("z_complex:", type(z_complex))


#imp points 
# 1. Python is dynamically typed → Variable type change kar sakte ho
# 2. Strings use single or double quotes → 'Hello' or "Hello"
# 3. List is mutable, tuple is immutable
# 4. Dictionary stores key-value pairs, keys must be unique
# 5. Sets store unique elements, order is not guaranteed
# 6. bool has only True or False
# 7. None represents absence of value
# 8. Use type() function to check data type
