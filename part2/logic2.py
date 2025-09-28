# Logic - 2
# make_chocolate
def make_chocolate(small, big, goal):
    x = goal - 5*big
    if x > 0 and x <= small:
        return x
    else:
        for _ in range(1,big+1):
            x = goal - 5*(big-_)
            if x > 0 and x <= small:
                return x  
    return -1




# lone_sum
def lone_sum(a, b, c):
    if a == b == c:
        return 0
    elif a == c:
        return b
    elif a == b:
        return c
    elif b == c:
        return a
    else:
        return a + b + c




# lucky_sum
def lucky_sum(a, b, c):
  sum = 0
  if a != 13:
    sum += a
    if b != 13:
      sum += b
      if c != 13:
        sum += c
  return sum




# no_teen_sum
def no_teen_sum(a, b, c):
    return fix_teen(a) + fix_teen(b) + fix_teen(c)
def fix_teen(n):
    l = [13, 14, 17, 18, 19]
    for i in l:
        if n == i:
            return 0
    return n




# close_far
def close_far(a, b, c):
    if abs(b - a) == 1:
        if abs(c - b) >= 2:
            return True
        else:
            return False
    elif abs(c - a) == 1:
        if abs(b - c) >= 2:
            return True
        else:
            return False




# make_bricks
def make_bricks(small, big, goal):
    for i in range(0, big + 1):
        x = goal - 5*i
        if x <= small:
            if x >= 0:
                return True
            else:
                return False
        else:
            continue
    return False




# round_sum
def round10(num):
    n = num % 10
    if n >= 5:
        for i in range(0, 10+1):
            if (num + i) % 10 == 0:
                return int(num + i)
    else:
        for i in range(0, 10+1):
            if (num - i) % 10 == 0:
                return int(num - i)
def round_sum(a, b, c):
    return round10(a) + round10(b) + round10(c)