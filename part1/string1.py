# String - 1
# hello_name
def hello_name(name):
    return "Hello " + name + "!"

# make_abba
def make_abba(a, b):
    return a + b + b + a

# make_tags
def make_tags(tag, word):
    str = "<{0}>{1}</{0}>"
    return str.format(tag, word)

# make_out_word
def make_out_word(out, word):
    left = out[0:2]
    right = out[2:]
  
    return left + word + right

# extra_end
def extra_end(str):
    return str[len(str) - 2:] * 3

# first_two
def first_two(str):
    if len(str) >= 2:
        return str[0:2]
    else:
        return str

# first_half
def first_half(str):
    n = int(len(str) / 2)
    return str[0:n]

# without_end
def without_end(str):
    return str[1:len(str) - 1]

# combo_string
def combo_string(a, b):
    if len(a) < len(b):
        long = b
        short = a
    else:
        long = a
        short = b

    return short + long + short

# non_start
def non_start(a, b):
    return a[1:] + b[1:]

# left2
def left2(str):
    if len(str) >= 3:
        f = str[0:2]
        s = str[2:]
        return s + f
    else:
        return str
