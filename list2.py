# List - 2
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

def big_diff(nums):
    nums.sort()
    return nums[len(nums)-1] - nums[0]

def count_evens(nums):
    n = 0
    for i in nums:
        if i % 2 == 0:
            n += 1
    return n

def sum67(nums):                          
    sum = 0                                   
    n = delete(nums)                          
    for _ in n:                               
        sum += _                                  
    return sum                                        
def delete(x):                                    
    s = 0                                             
    e = 0                                         
    for i in range(len(x[s:])):                       
        if s == 0 and x[i] == 6:              
            s = i     
        if x[i] == 7 and x[s] == 6:
            e = i
            break
        else:
            continue 
    if s >= 0 and e > 0:
        x = x[:s] + x[e+1:]
        return delete(x)
    else:
        return x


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

print(sum67([1,6,2,6,3,7,8]))

def sum(num):
    sum = 0

    while num > 0:
        n = num % 10
        sum += n
        num //= 10
    return sum

def decode(n):
    for i in range(n+1):
        if i + sum(i) == n:
            return i
    return -1

print(decode(1))