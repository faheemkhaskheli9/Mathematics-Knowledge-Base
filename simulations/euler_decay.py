from math import exp, isfinite
def decay(n, k=1.0, y0=1.0):
    if type(n) is not int or n<1 or not isfinite(k) or k<0 or not isfinite(y0):
        raise ValueError("invalid input")
    y=y0
    for _ in range(n): y-=k*y/n
    return y
if __name__=="__main__":
    exact=exp(-1)
    errors=[abs(decay(n)-exact) for n in (10,20,40)]
    assert errors[0]>errors[1]>errors[2]
    print("steps,error")
    for n,e in zip((10,20,40),errors): print(f"{n},{e}")
