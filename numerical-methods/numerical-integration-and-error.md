# Numerical integration and error

Status: draft (not independently reviewed)

## Concepts

Approximate an integral by partitioning its interval and summing trapezoids. For smooth functions, reducing uniform step size reduces truncation error; floating point error limits precision.

## Worked example

For f(x)=x² on [0,1], one trapezoid gives 0.5 versus exact 1/3. Refinement reduces the difference.

## Limitations and assumptions

Discontinuities, oscillations and cancellation can defeat naive refinement. Compare multiple resolutions.

## References

- https://openstax.org/student-hub
