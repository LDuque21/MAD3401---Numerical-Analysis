# I tried translating Muller's method to Python using ChatGPT multiple times
# The result was instable, unrunnable code
# Full credits to Pedro Remior for this code

import sys
import math
import cmath

ZERO = 1.0E-20

def horner_eval(coeffs, x):
    """Evaluate polynomial with coeffs in ascending order at x (supports real or complex)."""
    # coeffs: [a0, a1, ..., a_n] representing a0 + a1*x + ... + a_n*x^n
    val = coeffs[-1]
    for a in reversed(coeffs[:-1]):
        val = val * x + a
    return val

def get_input():
    ok = False
    coeffs = None
    M = None
    N = None
    while not ok:
        print("Choice of input method:")
        print("1. Input entry by entry from keyboard")
        print("2. Input data from a text file")
        flag = input("Choose 1 or 2 please\n").strip()
        if flag not in ("1","2"):
            continue
        flag = int(flag)
        if flag == 1:
            while True:
                try:
                    n = int(input("Input the degree n of the polynomial\n"))
                except Exception:
                    print("Number must be an integer")
                    continue
                if n <= 0:
                    print("n must be a positive integer")
                    continue
                N = n + 1
                coeffs = []
                print("Input the coefficients of the polynomial in ascending order of exponent")
                for i in range(N):
                    while True:
                        try:
                            a = float(input(f"Input A({i})\n"))
                            coeffs.append(a)
                            break
                        except Exception:
                            print("Invalid input")
                ok = True
                break
        else:
            ans = input("Is there a text file containing the coefficients in ascending order of exponent? Enter Y or N\n").strip().lower()
            if ans != 'y':
                print("Please create the input file. The program will end so the input file can be created.")
                return False, None, None, None, None
            name = input("Input the file name in the form - drive:name.ext (for example: C:\\path\\data.txt)\n")
            try:
                with open(name, "r") as f:
                    # read all floats
                    toks = []
                    for line in f:
                        toks.extend(line.strip().split())
                while True:
                    try:
                        n = int(input("Input n\n"))
                    except Exception:
                        print("Number must be an integer")
                        continue
                    if n <= 0:
                        print("Number must be a positive integer")
                        continue
                    N = n + 1
                    if len(toks) < N:
                        print("Not enough coefficients in file")
                        return False, None, None, None, None
                    coeffs = [float(toks[i]) for i in range(N)]
                    ok = True
                    break
            except Exception as e:
                print("Could not open/read file:", e)
                return False, None, None, None, None

    if coeffs[-1] == 0.0:
        print("Leading coefficient is 0 - error in input")
        return False, None, None, None, None

    if N == 2:
        P = -coeffs[0] / coeffs[1]
        print(f"Polynomial is linear: root is {P:11.8f}")
        return False, None, None, None, None

    # tolerance
    while True:
        try:
            tol = float(input("Input tolerance\n"))
            if tol <= 0.0:
                print("Tolerance must be positive")
                continue
            break
        except Exception:
            print("Invalid input")
    # max iterations
    while True:
        try:
            M = int(input("Input maximum number of iterations - no decimal point\n"))
            if M <= 0:
                print("Must be positive integer")
                continue
            break
        except Exception:
            print("Invalid input")
    # starting values
    while True:
        try:
            x0 = float(input("Input the first of three starting values\n"))
            x1 = float(input("Input the second of three starting values\n"))
            x2 = float(input("Input the third starting value\n"))
            break
        except Exception:
            print("Invalid input")

    return True, coeffs, [x0, x1, x2], tol, M

def output_choice():
    while True:
        try:
            flag = int(input("Select output destination\n1. Screen\n2. Text file\nEnter 1 or 2\n"))
            if flag not in (1,2):
                raise ValueError
            break
        except Exception:
            print("Enter 1 or 2")
    if flag == 2:
        name = input("Input the file name (e.g. C:\\path\\name.ext)\n")
        try:
            out = open(name, "w")
        except Exception as e:
            print("Could not open file:", e)
            sys.exit(1)
    else:
        out = sys.stdout

    print("MULLERS METHOD", file=out)
    print("The output is i, approximation x(i), f(x(i))", file=out)
    print("", file=out)
    print("Three columns means the results are real numbers,", file=out)
    print("Five columns means the results are complex numbers with real and imaginary parts of x(i)", file=out)
    print("followed by real and imaginary parts of f(x(i)).", file=out)
    print("", file=out)
    return out

def format_real_line(i, x, f, out):
    print(f"{i} {x: .12f} {f: .12f}", file=out)

def format_complex_line(i, z, fz, out):
    print(f"{i} {z.real: .12f} {z.imag: .12f} {fz.real: .12f} {fz.imag: .12f}", file=out)

def mullers_method():
    print("This is Mullers Method.")
    ok, coeffs, X, TOL, M = get_input()
    if not ok:
        return
    out = output_choice()

    # Evaluate F at X[0], X[1], X[2]
    F = [None]*4
    for i in range(3):
        F[i] = horner_eval(coeffs, X[i])

    # ISW: 0 real arithmetic, 1 complex arithmetic
    ISW = 0
    H = [0.0, 0.0, 0.0]
    DEL1 = [0.0, 0.0]
    H[0] = X[1] - X[0]
    H[1] = X[2] - X[1]
    DEL1[0] = (F[1] - F[0]) / H[0]
    DEL1[1] = (F[2] - F[1]) / H[1]
    DEL = (DEL1[1] - DEL1[0]) / (H[1] + H[0])
    I = 3
    OK = True

    while (I <= M) and OK:
        if ISW == 0:
            B = DEL1[1] + H[1] * DEL
            D = B*B - 4.0 * F[2] * DEL
            if D >= 0.0:
                # real arithmetic
                if abs(DEL) <= ZERO:
                    # straight line
                    if abs(DEL1[1]) <= ZERO:
                        print("Horizontal Line", file=out)
                        OK = False
                    else:
                        X3 = (F[2] - DEL1[1] * X[2]) / DEL1[1]
                        H[2] = X3 - X[2]
                else:
                    D_sqrt = math.sqrt(D)
                    E = B + D_sqrt
                    if abs(B - D_sqrt) > abs(E):
                        E = B - D_sqrt
                    H[2] = -2.0 * F[2] / E
                    X3 = X[2] + H[2]
                if OK:
                    F3 = horner_eval(coeffs, X3)
                    F[3] = F3
                    # print real 3-column line
                    format_real_line(I, X3, F3, out)
                    if abs(H[2]) < TOL:
                        print("\nMethod Succeeds", file=out)
                        print(f"Approximation is within {TOL:.10e}", file=out)
                        print(f"in {I} iterations", file=out)
                        OK = False
                    else:
                        # shift
                        H[0] = H[1]
                        H[1] = H[2]
                        X[0] = X[1]
                        X[1] = X[2]
                        X[2] = X3
                        F[0] = F[1]
                        F[1] = F[2]
                        F[2] = F3
                        DEL1[0] = DEL1[1]
                        DEL1[1] = (F[2] - F[1]) / H[1]
                        DEL = (DEL1[1] - DEL1[0]) / (H[1] + H[0])
            else:
                # switch to complex arithmetic
                ISW = 1
                Z = [complex(X[i], 0.0) for i in range(3)]
                G = [complex(F[i], 0.0) for i in range(3)]
                CDEL1 = [complex(DEL1[i], 0.0) for i in range(2)]
                CH1 = [complex(H[i], 0.0) for i in range(2)]
                CDEL = complex(DEL, 0.0)
        if ISW == 1 and OK:
            # complex arithmetic
            # use Z, G, CDEL1, CH1, CDEL
            if abs(CDEL) <= ZERO:
                if abs(CDEL1[1]) <= ZERO:
                    print("horizontal line - complex", file=out)
                    OK = False
                else:
                    # straight line but not horizontal
                    z3 = G[2] / CDEL1[1]
                    Z3 = z3
                    CH2 = Z3 - Z[2]
                    CH2 = complex(CH2.real, CH2.imag)
                    CH2_val = CH2
                    Z3 = Z3
                # assign for consistency
                Z3 = Z3
                CH1_2 = CH2_val
            else:
                # not straight line
                # CBR = CDEL1[1] + CH1[1]*CDEL
                CBR = CDEL1[1] + CH1[1] * CDEL
                # compute sqrt of (CBR^2 - 4*G[2]*CDEL)
                QR = CBR
                FR = QR * CBR
                Ctemp = CBR*CBR - 4.0 * G[2] * CDEL
                sqrt_ctemp = cmath.sqrt(Ctemp)
                CDR = sqrt_ctemp
                CER = CBR + CDR
                FR_alt = CBR - CDR
                # pick larger magnitude to avoid cancellation
                if abs(FR_alt) > abs(CER):
                    CER = FR_alt
                ER = G[2] / CER
                CH2 = -2.0 * ER
                Z3 = Z[2] + CH2
            # evaluate polynomial at Z3
            G3 = horner_eval(coeffs, Z3)
            # print complex five-column line
            format_complex_line(I, Z3, G3, out)
            # check convergence
            if abs(CH2) <= TOL:
                print("\nMethod Succeeds", file=out)
                print(f"Approximation is within {TOL:.8e}", file=out)
                print(f"in {I} iterations", file=out)
                OK = False
            else:
                # shift arrays (complex)
                CH1 = [CH1[1], CH2]
                Z = [Z[1], Z[2], Z3]
                G = [G[1], G[2], G3]
                CDEL1 = [CDEL1[1], (G[2] - G[1]) / CH1[1]]
                CDEL = (CDEL1[1] - CDEL1[0]) / (CH1[1] + CH1[0])
        I += 1

    if (I > M) and OK:
        print("Method failed to give accurate approximation.", file=out)
    if out is not sys.stdout:
        out.close()

if __name__ == "__main__":
    mullers_method()