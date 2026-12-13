print("Library check-in")

# 4. TypeError: 'str' object is not callable
input_title = input("Enter book title: ")
pages = 300
print("Title:", input_title)

# 2. TypeError: can only concatenate str (not "int") to str
print("Pages: ", pages)

# 3. NameError: name 'true' is not defined. Did you mean: 'True'?
is_rare = True
print("Rare:", is_rare)

reader = input("Enter reader name: ")

# 1. SyntaxError: '(' was never closed
print("Reader:", reader)
