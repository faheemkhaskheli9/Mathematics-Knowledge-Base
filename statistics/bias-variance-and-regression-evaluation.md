# Bias variance and regression evaluation

Status: draft (not independently reviewed)

## Concepts

Expected squared prediction error can be decomposed into squared bias, variance and irreducible noise under a fixed test distribution and suitable assumptions. Estimate out-of-sample error on independent held-out data, not training residuals.

## Worked example

If an estimator produces values 2 and 4 with equal probability for target 3, its mean is 3, squared bias is zero, and variance is 1. With noiseless target, its expected squared error is 1.

## Limitations and assumptions

This decomposition depends on squared loss; other losses differ. Leakage or distribution shift can invalidate validation estimates.

## Exercise

Verify the identity E[(X−a)²]=Var(X)+(E[X]−a)² for three equally likely values.

## References

- https://stat154.berkeley.edu/fall-2025/lectures/unit3/unit3_biasvar.html
