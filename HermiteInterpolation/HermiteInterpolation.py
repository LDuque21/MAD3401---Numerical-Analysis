# Hermite Interpolation
# Luis Duque - PID: 6410684
import time

def dividedDifferences(x1, x2, fx1, fx2): 
    print (f"fx2: {fx2}, fx1: {fx1}, x1: {x2}, x2: {x1}")
    time.sleep(0.1)
    return (fx2 - fx1) / (x2 - x1)

def hermiteEvaluation(z, Q, t):
    m = len(z)
    result = Q[0][0] # This represent f[z0]
    product = 1.0 # This represents the (x - zi) terms

    for i in range(1, m): # Start at one since final term is (n - zk-1)
        product *= (t - z[i-1])
        result += Q[i][i] * product

    print(f"Hermite Polynomial Evaluation: {result}")

def hermiteInterpolation(x, y, dy, t):
    n = len(x)
    m = 2*n

    # These need to be 2D arrays to properly adjust the values
    # This also allows for easier printing later
    
    z = [0.0] * m 
    Q = [[0 for j in range(m)] for i in range(m)] # 2D array initialization

    for i in range(n):
        z[2*i] = x[i]
        z[2*i+1] = x[i]
        Q[2*i][0] = y[i]
        Q[2*i+1][0] = y[i]

    # This first loop is specifically for the first divided difference that needs derivatives
    for i in range(1, m):
        if (z[i] == z[i-1]):
            Q[i][1] = dy[i//2]
        else:
            Q[i][1] = dividedDifferences(z[i], z[i-1], Q[i][0], Q[i-1][0])

    # This loop is for the rest of the divided differences
    for j in range(2, m):
        for i in range(j, m):
            Q[i][j] = dividedDifferences(z[i], z[i-j], Q[i][j-1], Q[i-1][j-1])

    # Print the divided difference table
    for i in range(len(Q)):
        print(f"{i} |", end=" ")
        for j in range(i + 1):  
            print(f"{Q[i][j]}", end=" ")
        print()  # move to next line

    
    hermiteEvaluation(z, Q, t)


# Receive inputs for interpolation
with open('input.txt', 'r') as file:
    lines = file.readlines()

    lines[0] = lines[0].replace("x: ", "")
    lines[1] = lines[1].replace("f(x): ", "")
    lines[2] = lines[2].replace("f'(x): ", "")
    lines[3] = lines[3].replace("n: ", "")

    
    x_values = []
    y_values = []
    dy_values = []
    t = int(lines[3].strip())
    
    for i in range(0, 3): # Set as 3 for default for x, y, dy
        lines[i] = lines[i].strip()
        print(lines[i])
    
    x  = [float(t) for t in lines[0].split()]
    y  = [float(t) for t in lines[1].split()]
    dy = [float(t) for t in lines[2].split()]

    x_values.append(x)
    y_values.append(y)
    dy_values.append(dy)

    hermiteInterpolation(x, y, dy, t)

    # Sample input.txt content:
    # x: 0 3 5 8 13
    # f(x): 0 225 383 623 993 
    # f'(x): 75 77 80 74 72
    # n: 10