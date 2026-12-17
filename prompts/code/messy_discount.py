# A working but messy function from our old billing code. Lab 2 asks Gemini to explain and refactor it.
def calc(p, t, c=None):
    if t == "gold":
        d = 0.2
    elif t == "silver":
        d = 0.1
    else:
        d = 0
    x = p - p * d
    if c != None:
        if c == "FEST50":
            if x > 500:
                x = x - 50
        if c == "NEW10":
            x = x - x * 0.1
    if x < 0:
        x = 0
    return round(x * 1.18, 2)
