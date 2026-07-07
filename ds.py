# Quick Refresher

# list
list = [1,2,3,4,5]
print(list)
print(list[0:3])
print(list[-1:3])
list.insert(5, 6)
list.append(7)
print(list)
nums_double = []

print("different ways to iterate a list:")

for num in list:
    nums_double.append(num * 2)
print(nums_double)

for i in range(len(list)):
    print(list[i])

for i, value in enumerate(list):
    print(i, value)

# string
name = "python"
print(name[:]) 
print(f"{name} for network automation")

# tuple - immutable
nums = (1,2,3,4,5) 
nums  = nums + (6,7)
print(nums )

# set
unique = {1,2,3,4,4,5}
print(unique)

# dict
interfaces = {
    "et1": {"status": "up"},
    "et2": {"status": "down"},
    "et3": {"status": "up"},
}

for key, value in interfaces.items():
    print(key, value)