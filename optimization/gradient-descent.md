# Gradient descent

Status: draft (not independently reviewed)

## Concepts

Gradient descent updates x by subtracting a positive step size times the gradient of an objective. For a smooth convex quadratic, an appropriate step contracts distance to the minimum. Monitor objective and gradient norm, not just iteration count.

## Worked example

Minimize (x−3)² from x=0 with step 0.25. The first update is 1.5 and each subsequent distance halves.

## Limitations and assumptions

Large steps may diverge. Nonconvex problems can have multiple stationary points; convergence is not a guarantee of global optimality.

## References

- https://www.ocw.mit.edu/courses/6-251j-introduction-to-mathematical-programming-fall-2009/
