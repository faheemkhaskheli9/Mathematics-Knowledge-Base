# Least squares and projections

Status: draft (not independently reviewed)

## Concepts

For a matrix A with full column rank, minimize squared residual norm ||Ax−b||². At the solution the residual is orthogonal to the column space: Aᵀ(Ax−b)=0. QR or SVD methods avoid directly squaring the condition number through the normal equations.

## Worked example

Fit a line through (0,1), (1,3), (2,5): the exact solution is intercept 1 and slope 2. With additional noise, residuals need not vanish.

## Limitations and assumptions

Rank deficiency may make coefficients nonunique. Large residuals can indicate a poor model; a small training error does not imply good prediction.

## Exercise

Derive the slope formula for centered x, then use shifted x to verify prediction invariance.

## References

- https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-16-projection-matrices-and-least-squares/
