nums = [1, 2, 3, 2, 4, 3, 1]

# output => nums = [1, 2, 3, 4]

seen = {}

res = []

for num in nums:
    if num in seen:
        continue
    else:
        seen[num] = True
        res.append(num)

print(nums)
print(res)