# List - 2
# sum13
def sum13(nums):
    sum = 0
    i = 0
    while i < len(nums):
        if nums[i] == 13:
            i += 2
        else:
            sum += nums[i]
            i += 1     
    return sum

# centered_average
def centered_average(nums):
    for i in range(len(nums)):                                    
        swapped = False                                           
        for j in range(len(nums) - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
                swapped = True
        if not swapped:
            sum = 0
            nums.remove(nums[0])
            nums.remove(nums[len(nums)-1]) 
            for i in range(len(nums)):
                try:
                    if nums[i] == nums[i+1]:
                        nums.remove(nums[i])
                except IndexError:
                    pass
            for _ in nums:
                sum += _
            return sum//len(nums)

# big_diff
def big_diff(nums):
    nums.sort()
    return nums[len(nums)-1] - nums[0]

# count_evens
def count_evens(nums):
    n = 0
    for i in nums:
        if i % 2 == 0:
            n += 1
    return n

# sum67
def sum67(nums):
    total = 0
    in_section = False
    for num in nums:
        if num == 6:
            in_section = True
        if not in_section:
            total += num
        if num == 7 and in_section:
            in_section = False
    return total

# has22
def has22(nums):
    for i in range(len(nums)-1):
        if nums[i] == 2 and nums[i+1] == 2:
            return True
    return False