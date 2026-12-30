def solve(x=0.0, step=0.25, iterations=20):
    if not 0 < step < 1 or iterations < 0:
        raise ValueError("require 0 < step < 1 and nonnegative iterations")
    for _ in range(iterations):
        x -= step * 2 * (x - 3)
    return x
if __name__ == "__main__":
    assert abs(solve()-3) < 1e-5
    print("quadratic minimizer", solve())
