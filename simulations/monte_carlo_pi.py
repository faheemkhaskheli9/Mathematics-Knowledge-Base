from random import Random
def estimate(n=100000, seed=42):
    if n <= 0: raise ValueError("n must be positive")
    rng = Random(seed)
    inside = sum(rng.random()**2 + rng.random()**2 <= 1 for _ in range(n))
    return 4 * inside/n
if __name__ == "__main__":
    value=estimate()
    assert abs(value-3.14159265) < 0.04
    print("seeded Monte Carlo estimate", value)
