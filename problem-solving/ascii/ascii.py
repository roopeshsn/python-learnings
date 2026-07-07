print(chr(97))
print(chr(98))

print(ord('a'))
print(ord('b'))

name = "roopesh"
ascii_values = [ord(char) for char in name]
print(ascii_values)

string = "abcdefg"
ascii_values = [ord(char) for char in string]
print(ascii_values)
total = sum(ascii_values)
print(total)