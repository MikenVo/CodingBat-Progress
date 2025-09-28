# WARM UP 2
# string_times
def string_times(str, n):
    return str*n



# string_bits
def string_bits(str):
    s = list(str)
    n = []
    for i in range(len(s)):
        if i % 2 == 0:
            n.append(s[i])
    return "".join(n)




# front_times
def front_times(str, n):
    if len(str) >= 3:
        return str[:3] * n
    else:
        return str * n



# array_count9
def array_count9(nums):
    return nums.count(9)



# array123
def array123(nums):
    try:
        if len(nums) > 0:
            order = False
            for i in range(len(nums)):
                if nums[i + 1] - nums[i] == 1:
                    if nums[i + 2] - nums[i + 1] == 1:
                        order = True
                        break
        else:
            return False

        if order:
            return True
    except IndexError:
        if not order:
            return False



# last2
def last2(str):
    n = 0
    for i in range(len(str)-2):
        if str[i:i+2] == str[len(str)-2:]:
            n += 1
    return n



# string_splosion
def string_splosion(str):
    s = ""
    for i in range(len(str)+1):
        s += str[:i]
    return s




# array_front9
def array_front9(nums):
    nined = False
    if len(nums) >= 2:
      try:
        for i in range(0,4):
            if nums[i] == 9:
                nined = True
                break
      except IndexError:
        nined = False
      
    return nined




# string_match
def string_match(a, b):
    n = 0

    if len(a) > len(b):
        sl = len(b)
    elif len(a) < len(b):
        sl = len(a)
    else:
        sl = len(a)

    for i in range(sl - 1):
        if a[i:i+2] == b[i:i+2]:
            n += 1

    return n