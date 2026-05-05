favLang = 'python                    '
favLang2 = '      javascript'
favLang3 = '   luau    '

favLang.rstrip() # Removes all whitespace from right side of string
favLang2.lstrip() # Removes all whitespace from left side of string
favLang3.strip() # Removes all whitespace from string
 
# Removing Prefixes
nostarch_url = 'https://nostarch.com'
k = nostarch_url.removeprefix("https://")
print(k) #returns 'nostarch.com'
