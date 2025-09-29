# List - 1
# first_last6
def first_last6(nums):
    if nums[0] == 6 or nums[len(nums)-1] == 6:
        return True
    else:
        return False

# same_first_last
def same_first_last(nums):
    if len(nums) == 1:
        return True
    elif len(nums) == 0:
        return False
    else:
        if nums[0] == nums[len(nums)-1]:
            return True
        else:
            return False

# make_pi
def make_pi():
    return [3, 1, 4]

# common_end
def common_end(a, b):
    if a[0] == b[0] or a[len(a)-1] == b[len(b)-1]:
        return True
    else:
        return False

# sum3
def sum3(nums):
    re = 0
    for i in nums:
        re += i
        
    return re

# rotate_left3
def rotate_left3(nums):
    nums.reverse()
    
    first = nums[0]
    next = nums[1]
    
    nums[0] = next
    nums[1] = first
    
    return nums

# reverse3
def reverse3(nums):
    nums.reverse()
    return nums

# max_end3
def max_end3(nums):
    n = []
    if nums[0] < nums[len(nums)-1]:
        for i in range(1,4):
            n.append(nums[len(nums)-1])
    else:
        for i in range(1,4):
            n.append(nums[0])
        
    return n

# sum2
def sum2(nums):
    if len(nums) == 0:
        return 0
    elif len(nums) == 1:
        return nums[0]
    elif len(nums) == 2:
        return nums[0] + nums[len(nums)-1]
    else:
        return nums[0] + nums[1]

# middle_way
def middle_way(a, b):
    n = []
    n.append(a[1])
    n.append(b[1])
    
    return n

# make_ends
def make_ends(nums):
    n = []
    
    if len(nums) == 1:
        for i in range(0,2):
            n.append(nums[0])
    elif len(nums) == 2:
        return nums
    else:
        n.append(nums[0])
        n.append(nums[len(nums)-1])
        
    return n

# has23
def has23(nums):
    if nums[0] == 2 or nums[1] == 2:
        return True
    elif nums[0] == 3 or nums[1] == 3:
        return True
    else:
        return False