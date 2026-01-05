# NEWTON-RAPHSON ALGORITHM 2.3 (Python translation)

import math
import sys

true = 1
false = 0

def absval(val: float) -> float:
    return val if val >= 0 else -val

# --- Change these two functions for a new problem ---
def F(x: float) -> float:
    # Example: f(x) = (x - 2.0) * x * x - 5.0 
    return x**3 - 2.0 * x * x - 5

def FP(x: float) -> float:
    # f'(x) = 3x^2 - 4x
    return 3*x*x - 4.0 * x 
# ----------------------------------------------------

def INPUT():
    """
    Replicates the original INPUT() behavior:
    - Asks if F and F' are defined
    - Reads p0, TOL, NO
    Returns (OK, p0, TOL, NO)
    """
    print("This is Newtons Method.")
    print("Have the functions F and F' been created in the program")
    print("immediately preceding the INPUT function?")
    print("Enter Y or N")
    AA = sys.stdin.readline().strip()

    if AA not in ('Y', 'y'):
        print("The program will end so that the functions F and F' can be created")
        return (false, None, None, None)

    OK = false
    print("Input initial approximation")
    P0 = float(sys.stdin.readline().strip())

    while not OK:
        print("Input tolerance")
        TOL = float(sys.stdin.readline().strip())
        if TOL <= 0.0:
            print("Tolerance must be positive")
        else:
            OK = true

    OK = false
    while not OK:
        print("Input maximum number of iterations - no decimal point")
        NO = int(sys.stdin.readline().strip())
        if NO <= 0:
            print("Must be positive integer")
        else:
            OK = true

    return (true, P0, TOL, NO)

def OUTPUT():
    """
    Replicates OUTPUT() behavior:
    - Choose destination: screen or text file
    - Choose amount of output: 1 answer-only, 2 all intermediates
    Returns (OUP, FLAG) where OUP is a file-like object and FLAG in {1,2}
    """
    print("Select output destination")
    print("1. Screen")
    print("2. Text file")
    print("Enter 1 or 2")
    dest = int(sys.stdin.readline().strip())

    if dest == 2:
        print("Input the file name in the form - drive:name.ext")
        print("For example:   A:OUTPUT.DTA")
        name = sys.stdin.readline().strip()
        OUP = open(name, "w")
    else:
        OUP = sys.stdout

    print("Select amount of output")
    print("1. Answer only")
    print("2. All intermeditate approximations")
    print("Enter 1 or 2")
    FLAG = int(sys.stdin.readline().strip())

    print("Newtons Method")
    if OUP is sys.stdout:
        # Mirror C program's header to the chosen output (as in C, printed via fprintf to *OUP)
        pass
    OUP.write("Newtons Method\n")
    if FLAG == 2:
        OUP.write("  I                P             F(P)\n")
    return OUP, FLAG

def newton_method():
    OK, P0, TOL, NO = INPUT()
    if not OK:
        return

    OUP, FLAG = OUTPUT()

    F0 = F(P0)
    # STEP 1
    I = 1
    OK = true

    # STEP 2
    while (I <= NO) and OK:
        # STEP 3: compute P(I)
        FP0 = FP(P0)
        if FP0 == 0.0:
            # Avoid division by zero; mimic unsuccessful termination
            OUP.write(f"\nIteration number {NO} gave approximation {P0:.10e}\n")
            OUP.write(f"with F(P) = {F0:.10e} not within tolerance  {TOL:.10e}\n")
            if OUP is not sys.stdout:
                OUP.close()
            return

        D = F0 / FP0

        # STEP 6
        P0 = P0 - D
        F0 = F(P0)

        if FLAG == 2:
            # "%3d   %14.8e   %14.7e\n"
            OUP.write(f"{I:3d}   {P0:14.8e}   {F0:14.7e}\n")

        # STEP 4
        if absval(D) < TOL:
            OUP.write(f"\nApproximate solution = {P0:.10e}\n")
            OUP.write(f"with F(P) = {F0:.10e}\n")
            OUP.write(f"Number of iterations = {I}\n")
            OUP.write(f"Tolerance = {TOL:.10e}\n")
            OK = false
        else:
            # STEP 5
            I += 1

    if OK:
        # STEP 7: Unsuccessful
        OUP.write(f"\nIteration number {NO} gave approximation {P0:.10e}\n")
        OUP.write(f"with F(P) = {F0:.10e} not within tolerance  {TOL:.10e}\n")

    if OUP is not sys.stdout:
        OUP.close()

if __name__ == "__main__":
    newton_method()
