'''
 - Lists are collections of things in a particular order, you can put strings or numbers or things i want in list
 - Lists are made with brackets []
 - You can access elements or INDEXES in a list
 - !!!! indexes start at 0 !!!!!
 - You can use string methods on elements like these too
 - Python has a special syntax in which if you use the index: [-1], it returns the last index of a dictionary
 - when you index with negative numbers, it returns the elements of a dictionary backwards
 - you can use individual values from lists and reference them
'''
# Example List:
bicycles = ["trek", "cannondale", "redline", "specialized"]
print(bicycles[0]) # Prints "trek"
print(bicycles[0].upper()) # prints "TREK"
print(bicycles[-1])
message = "My Least favorite bike of them all is %s." % bicycles[1]
message2 = f"My favorite bike of them all is {bicycles[2]}."
print(message)
print(message2)