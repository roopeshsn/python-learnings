# Move zeros to the end of list
# input => nums = [1, 0, 2, 0, 3]
# output => nums = [1, 2, 3, 0, 0]

nums = [1, 0, 2, 0, 3]

# We have pointer that point to index 0
# When we encounter a non-zero value then we copy the current element to the insert_position
# At the end we will fill zeros for the remaining positions
def move_zeros(nums):
    insert_position = 0

    for i, num in enumerate(nums):
        if num != 0:
            nums[insert_position] = nums[i]
            insert_position += 1
    
    while insert_position < len(nums):
        nums[insert_position] = 0
        insert_position += 1

move_zeros(nums)
print(nums)
