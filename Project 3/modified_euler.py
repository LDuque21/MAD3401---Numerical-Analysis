# Modified modified_euler's Method
# Luis Duque - PID: 6410684
import math


def dy(t, y):
    return t + y

# Real Solution
def function(t):
    return pow(math.e, t) - t - 1

def k1(t, y, h):
    return h * dy(t, y)

def k2(t, y, h):
    return h * dy(t+h, y + k1(t,y, h))

def modified_euler(t, y, h, r):
    steps = 0
    current = int(r[0])
    end = int(r[1])

    while current <= end:
        if current == r[0]:
            print(f"{steps}: Approximate: y({current}) = {y:>15.8f} | "
                  f"Real: y({current}) = {function(current):>14.8f} | "
                  f"Percent Error: 0.0000000000%")

        else:
            steps += 1
            y = y + (1/2) * (k1(t, y, h) + k2(t, y, h))
            t = t + h
            print(f"{steps}: Approximate: y({current:<4}) = {y:>12.8f} | "
                  f"Real: y({current}) = {function(current):>12.8f} | "
                  f"Percent Error: {abs((function(current)-y)/ function(current))*100:>12.8f}%")
        current += h
    return

with open ('input.txt', 'r') as f:
    lines = f.readlines()

    t0 = float(lines[0].replace('t0: ', ''))
    y0 = float(lines[1].replace('y0: ', ''))
    h = float(lines[2].replace('h: ', ''))
    r  = [float(x) for x in lines[3].replace('range: ', '').split()]
    print(y0, t0, h, r)

    modified_euler(float(t0), float(y0), float(h), r)