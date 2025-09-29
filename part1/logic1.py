# Logic - 1
# cigar_party
def cigar_party(cigars, is_weekend):
  if is_weekend == True:
    if 40 <= cigars:
      return True
    else:
      return False
  else:
    if 40 <= cigars <= 60:
      return True
    else:
      return False

# date_fashion
def date_fashion(you, date):
  if you <= 2 or date <= 2:
    if you >= 8 or date >= 8:
      return 0
    else:
      return 0
  else:
    if you >= 8 or date >= 8:
      return 2
    else:
      return 1

# squirrel_play
def squirrel_play(temp, is_summer):
  if is_summer == False:
    if 60 <= temp <= 90:
      return True
    else:
      return False
  else:
    if 60 <= temp <= 100:
      return True
    else:
      return False

# caught_speeding
def caught_speeding(speed, is_birthday):
  if is_birthday == True:
    if speed <= 65:
      return 0
    elif 66 <= speed <= 85:
      return 1
    else:
      return 2
  else:
    if speed <= 60:
      return 0
    elif 61 <= speed <= 80:
      return 1
    else:
      return 2

# sorta_sum
def sorta_sum(a, b):
  if 10 <= (a + b) <= 19:
    return 20
  else:
    return a + b

# alarm_clock
def alarm_clock(day, vacation):
  if vacation == True:
    if day == 0 or day == 6:
      return "off"
    else:
      return "10:00"
  else:
    if day == 0 or day == 6:
      return "10:00"
    else:
      return "7:00"

#love6
def love6(a, b):
  if a == 6 or b == 6 or a + b == 6 or abs(a - b) == 6:
    return True
  else:
    return False

# in1to10
def in1to10(n, outside_mode):
  if outside_mode == True:
    if n <= 1 or 10 <= n:
      return True
    else:
      return False
  else:
    if 1 <= n <= 10:
      return True
    else:
      return False

# near_ten
def near_ten(num):
  if num % 10 == 0:
    return True
  elif (num + 2) % 10 == 0 or (num - 2) % 10 == 0:
    return True
  elif (num + 1) % 10 == 0 or (num - 1) % 10 == 0:
    return True
  else:
    return False