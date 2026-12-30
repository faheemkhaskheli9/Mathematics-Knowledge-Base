# First order differential equations

Status: draft (not independently reviewed)

## Concepts

An ordinary differential equation specifies a state derivative as a function of time and state. For y′=−ky with k>0 and initial value y(0)=y0, the solution is y0 exp(−kt). Explicit Euler advances y by h times its derivative.

## Worked example

With y0=1, k=1 and h=0.1, Euler gives y1=0.9 and y2=0.81. The exact value at t=0.2 is exp(−0.2), about 0.819. See [Euler decay](../simulations/euler_decay.py).

## Limitations and assumptions

Explicit Euler is first-order for smooth problems; large steps can be unstable. A model may be physically inappropriate outside its assumptions.

## Exercise

Halve the step size twice and compare absolute errors at t=1.

## References

- https://ocw.mit.edu/courses/es-1803-differential-equations-spring-2024/mites_1803_s24_topic11.pdf
