# Bisection Method

def f(x):
    """Change this function to solve a different equation."""
    return (x - 2.0) * x * x - 5.0 
    # a) x^3 - 5x^2 + 2x = 0 -> (x - 5.0) * x * x + 2.0 * x
    # b) x^3 - 2x^2 - 5 = 0 -> (x - 2.0) * x * x - 5.0 

def bisection_method(a, b, tol, max_iter, verbose=False):
    """Implementation of the Bisection Method."""
    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        print("F(a) and F(b) have the same sign. Bisection method cannot proceed.")
        return None

    print("Bisection Method\n")

    for i in range(1, max_iter + 1):
        c = (b - a) / 2.0
        p = a + c
        fp = f(p)

        if verbose:
            print(f"{i:3d}   {p:15.8e}   {fp:15.7e}")

        if abs(fp) < 1e-20 or c < tol:
            print(f"\nApproximate solution P = {p:.8f}")
            print(f"with F(P) = {fp:.8f}")
            print(f"Number of iterations = {i}")
            print(f"Tolerance = {tol:.8e}")
            return p

        # Update interval
        if fa * fp > 0:
            a = p
            fa = fp
        else:
            b = p
            fb = fp

    # If no root found
    print(f"\nIteration number {max_iter} gave approximation {p:.8f}")
    print(f"F(P) = {fp:.8f} not within tolerance: {tol:.8e}")
    return None

def get_inputs():
    print("This is the Bisection Method.")
    confirm = input("Has the function f(x) been defined above? (Y/N): ").strip().lower()
    if confirm != 'y':
        print("Please define the function f(x) and restart the program.")
        return None

    # Get valid a, b
    while True:
        try:
            a, b = map(float, input("Input endpoints A < B separated by space: ").split())
            if a > b:
                a, b = b, a
            if a == b:
                print("A cannot equal B.")
                continue
            fa, fb = f(a), f(b)
            if fa * fb > 0:
                print("F(A) and F(B) have the same sign.")
                continue
            break
        except ValueError:
            print("Invalid input. Try again.")

    # Get valid tolerance
    while True:
        try:
            tol = float(input("Input tolerance: "))
            if tol <= 0:
                print("Tolerance must be positive.")
                continue
            break
        except ValueError:
            print("Invalid input. Try again.")

    # Get valid max iterations
    while True:
        try:
            max_iter = int(input("Input maximum number of iterations (integer): "))
            if max_iter <= 0:
                print("Must be a positive integer.")
                continue
            break
        except ValueError:
            print("Invalid input. Try again.")

    return a, b, tol, max_iter

def get_output_mode():
    while True:
        try:
            flag = int(input("Select output type:\n1. Answer only\n2. Show all iterations\nEnter 1 or 2: "))
            if flag in [1, 2]:
                return flag == 2
            else:
                print("Enter 1 or 2.")
        except ValueError:
            print("Invalid input. Try again.")

# Run the method interactively
if __name__ == "__main__":
    inputs = get_inputs()
    if inputs:
        a, b, tol, max_iter = inputs
        verbose = get_output_mode()
        bisection_method(a, b, tol, max_iter, verbose=verbose)
