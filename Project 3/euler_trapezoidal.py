# Euler-Trapezoidal Corrector Method
# Luis Duque - PID: 6410684
import math

def dy(t, y):
    return t + y

# Real Solution
def function(t):
    return pow(math.e, t) - t - 1

def euler_trapezoidal(t, y, h, r):
    steps = 0
    current = int(r[0])
    end = int(r[1])

    while current <= end:
        if current == r[0]:
            print(f"{steps}: Approximate: y({current}) = {y:>14.8f} | "
                  f"Real: y({current}) = {function(current):>14.8f} | "
                  f"Percent Error: 0.0000000000%")

        else:
            steps += 1
            fn1 = dy(t, y)
            yn1 = y + h * fn1

            fn2 = dy(t + h, yn1)

            y = y + (h/2) * (fn1 + fn2)
            t += h

            print(f"{steps}: Approximate: y({current:<2}) = {y:>12.8f} | "
                  f"Real: y({current}) = {function(current):>12.8f} | "
                  f"Percent Error: {abs((function(current)-y)/ function(current))*100:>12.8f}%")
        current += h
    return

with open ('inputQ2.txt', 'r') as f:
    lines = f.readlines()

    t0 = float(lines[0].replace('t0: ', ''))
    y0 = float(lines[1].replace('y0: ', ''))
    h = float(lines[2].replace('h: ', ''))
    r  = [float(x) for x in lines[3].replace('range: ', '').split()]
    print(y0, t0, h, r)

    euler_trapezoidal(float(t0), float(y0), float(h), r)