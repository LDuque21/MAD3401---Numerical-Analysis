# SECANT ALGORITHM 2.4 (Python translation)

import math
import sys

true = 1
false = 0

def absval(val: float) -> float:
    return val if val >= 0 else -val

# --- Change this function for a new problem ---
def F(x: float) -> float:
    # Example: f(x) = x^3 - 5x^2 + 2x
    return x**3 - 2.0 * x * x - 5
# ----------------------------------------------

def INPUT():
    """
    Replicates the original INPUT():
      - Asks if F is defined
      - Reads P0, P1, TOL, NO
    Returns (OK, P0, P1, TOL, NO)
    """
    print("This is the Secant Method.")
    print("Has the function F been created in the program immediately preceding")
    print("the INPUT function?")
    print("Enter Y or N")
    AA = sys.stdin.readline().strip()

    if AA not in ('Y', 'y'):
        print("The program will end so that the function F can be created")
        return (false, None, None, None, None)

    OK = false
    while not OK:
        print("Input initial approximations P0 and P1 separated by blank")
        parts = sys.stdin.readline().strip().split()
        if len(parts) < 2:
            print("Please enter two numbers separated by space")
            continue
        P0, P1 = float(parts[0]), float(parts[1])
        if P0 == P1:
            print("P0 cannot equal P1")
        else:
            OK = true

    OK = false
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

    return (true, P0, P1, TOL, NO)

def OUTPUT():
    """
    Replicates OUTPUT():
      - Choose destination: screen or text file
      - Choose amount of output: 1 answer-only, 2 all intermediates
    Returns (OUP, FLAG) where OUP is file-like and FLAG in {1,2}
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

    OUP.write("Secant Method\n")
    if FLAG == 2:
        OUP.write("  I                 P              F(P)\n")
    return OUP, FLAG

def secant_method():
    OK, P0, P1, TOL, NO = INPUT()
    if not OK:
        return

    OUP, FLAG = OUTPUT()

    # STEP 1
    I = 2
    F0 = F(P0)
    F1 = F(P1)
    running = true

    # STEP 2
    while (I <= NO) and running:
        # Guard against division by zero in the secant slope
        denom = (F1 - F0)
        if denom == 0.0:
            # Mimic unsuccessful termination
            P = P1  # latest approx
            FP = F1
            OUP.write(f"\nIteration number {NO:3d}")
            OUP.write(f" gave approximation {P:12.8f}\n")
            OUP.write(f"F(P) = {FP:12.8f} not within tolerance : {TOL:15.8e}\n")
            if OUP is not sys.stdout:
                OUP.close()
            return

        # STEP 3: compute P(I)
        P = P1 - F1 * (P1 - P0) / denom

        # STEP 4
        FP = F(P)
        if FLAG == 2:
            # "%3d   %15.8e   %15.8e \n"
            OUP.write(f"{I:3d}   {P:15.8e}   {FP:15.8e} \n")

        if absval(P - P1) < TOL:
            # Success
            OUP.write(f"\nApproximate solution P = {P:12.8f}\n")
            OUP.write(f"with F(P) = {FP:12.8f}\n")
            OUP.write(f"Number of iterations = {I:3d}")
            OUP.write(f"    Tolerance = {TOL:14.8e}\n")
            running = false
        else:
            # STEP 5
            I += 1
            # STEP 6: update
            P0, F0 = P1, F1
            P1, F1 = P, FP

    if running:
        # STEP 7: unsuccessful
        OUP.write(f"\nIteration number {NO:3d}")
        OUP.write(f" gave approximation {P:12.8f}\n")
        OUP.write(f"F(P) = {FP:12.8f} not within tolerance : {TOL:15.8e}\n")

    if OUP is not sys.stdout:
        OUP.close()

if __name__ == "__main__":
    secant_method()
