word = "programming"

counter = {}

for ch in word:
    counter[ch] = counter.get(ch, 0) + 1 # counter.get(num, 0) returns the value if the key exists otherwise returns 0

print(counter)

for key, value in counter.items():
    if value >= 2:
        print(key, value)