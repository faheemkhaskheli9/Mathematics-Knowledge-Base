def integrate(n):
    if n <= 0: raise ValueError("n must be positive")
    h=1/n
    return h*(0.5+sum((i*h)**2 for i in range(1,n)))
if __name__ == "__main__":
    assert abs(integrate(100)-1/3) < abs(integrate(10)-1/3)
    print("integral x^2 on [0,1]", integrate(100))
