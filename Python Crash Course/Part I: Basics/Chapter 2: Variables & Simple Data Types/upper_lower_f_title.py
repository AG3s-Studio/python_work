name = "ada lovelace"
print(name.title()) # title formats it to title form ; output: Ada Lovelace

name = "Ada Lovelace Er"
print(name.upper()) # Makes all chars upper case; output: ADA LOVELACE ER
print(name.lower()) # Makes all chars lower case; output: ada lovelace er

first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"

print(f"Hello, {full_name.title()}!") # output: Hello, Ada Lovelace!

print("Python")
print("\tPython") # \t adds a tab space before the word; output:    Python
print("Languages:\nPython\nC\nJavaScript") # \n adds a new line 
