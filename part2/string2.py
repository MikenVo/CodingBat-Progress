# String - 2
# double_char
def double_char(str):
    s = ""
    for i in str:
        s += i * 2
    return s




# count_hi
def count_hi(str):
    n = 0
    for i in range(len(str)-1):
        if str[i] + str[i+1] == "hi":
            n += 1
    
    return n




# cat_dog
def cat_dog(str):
    cat = 0
    dog = 0

    for i in range(len(str)-2):
        if str[i] + str[i+1] + str[i+2] == "cat":
            cat += 1
        elif str[i] + str[i+1] + str[i+2] == "dog":
            dog += 1
    
    if cat == dog:
        return True
    else:
        return False




# count_code
def count_code(str):
    n = 0

    for i in range(len(str)-3):
        if str[i] + str[i+1] + str[i+2] + str[i+3] == "code":
            n += 1
        elif str[i] == "c" and str[i+1] == "o" and str[i+2] != "d" and str[i+3] == "e":
            n += 1
    return n




# end_other
def end_other(a, b):
    a = a.lower()
    b = b.lower()

    if len(a) > len(b):
        for i in range(len(a)-len(b)+1):
            if a[i:] == b:
                return True
        return False
    else:
        for i in range(len(b)-len(a)+1):
            if b[i:] == a:
                return True
        return False




#xyz_there
def xyz_there(str):
    is_xyz = 0

    for i in range(len(str)-2):
        if str[i] + str[i+1] + str[i+2] == "xyz" and str[i-1] != ".":
            is_xyz += 1
    
    if is_xyz >= 1:
        return True
    else:
        return False