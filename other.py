def centered_average(nums):    
    nums.sort()
    return sum(nums[1:-1]) // (len(nums) - 2)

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