# Warmup - 1
# sleep_in
def sleep_in(weekday, vacation):
    if vacation == False:
        if weekday == False:
            return True
        else:
            return False
    else:
        return True

# monkey_trouble
def monkey_trouble(a_smile, b_smile):
    if (a_smile == True and b_smile == True) or (a_smile == False and b_smile == False):
        return True
    else:
        return False

# sum_double
def sum_double(a, b):
    if a == b:
        return 2*(a + b)
    else:
        return a + b
    
# diff21
def diff21(n):
    if n >= 21:
        return (abs(n - 21))*2
    else:
        return abs(n - 21)

# parrot_trouble
def parrot_trouble(talking, hour):
    if talking == False:
        return False
    else:
        if hour < 7 or hour > 20:
            return True
        else:
            return False

# makes10
def makes10(a, b):
    if a == 10 or b == 10 or (a + b == 10):
        return True
    else:
        return False

# near_hundred
def near_hundred(n):
    if 90 <= n <= 110 or 190 <= n <= 210:
        return True
    else:
        return False

# pos_neg
def pos_neg(a, b, negative):
    if negative == True:
        if a < 0 and b < 0:
            return True
        else:
            return False
    else:
        if (a < 0 and b > 0) or (a > 0 and b < 0):
            return True
        else:
            return False

# not_string
def not_string(str):
    if "not" in str[0:3]:
        return str
    else:
        return "not " + str

# missing_char
def missing_char(str, n):
    return str.replace(str[n],"")

# front_back
def front_back(str):
  if len(str) <= 1:
    return str
  
  mid = str[1:len(str)-1]
  
  return str[len(str)-1] + mid + str[0]

# front3
def front3(str):
    s = str[0:3]
    return s * 3