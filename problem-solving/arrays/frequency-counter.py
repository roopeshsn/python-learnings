nums = [1,2,1,3,4,5,6,3,4]

counter = {}

# for num in nums:
#     if num in counter:
#         counter[num] = counter[num] + 1
#     else:
#         counter[num] = 1

for num in nums:
    counter[num] = counter.get(num, 0) + 1 # counter.get(num, 0) returns the value if the key exists otherwise returns 0

print(counter)