---
title: Points that spread out
---

The crude Monte Carlo estimator of Chapter 1 has the root mean square error $\sigma/\sqrt{n}$ in every dimension. Its weak point is visible in a picture: independent points form clumps and leave holes. This chapter replaces the random points by points that are chosen to fill the cube evenly, and asks how much the error then falls.

## Three sets of 256 points

@fig:qmcd-opening shows three sets of 256 points: independent uniform points drawn with the seed $(2026, 51)$, the grid of the centres $((i + \frac{1}{2})/16, (j + \frac{1}{2})/16)$, and the first 256 Halton points of @sec:qmcd-halton. A function that depends only on $x_1$ sees only 16 of the grid points, while the 256 Halton values of $x_1$ are all different. The star discrepancy $D^*_n$ of @sec:qmcd-discrepancy measures the evenness with one number; the program gives $D^*_{256} = 0.0736$ for the random points, $0.0615$ for the grid and $0.0188$ for the Halton points.

## Errors in 2, 5 and 10 dimensions

Take again the integrand of @eq:mcin-exp-product,

$$ h_d(x) = \prod_{j=1}^d \frac{e^{x_j}}{e - 1} , \qquad \int_{[0,1]^d} h_d = 1 . $$

We compare three rules with $n = 2^{10}$ and $n = 2^{20}$ points. For Monte Carlo we give the root mean square error $\sigma_d/\sqrt{n}$, with

$$ \sigma_d^2 = \Big( \frac{e + 1}{2(e - 1)} \Big)^d - 1 , $$

since $\int_0^1 e^{2t} \, dt/(e - 1)^2 = (e + 1)/(2(e - 1))$. The grid rule takes the $k^d = n$ centres of the cubes of side $1/k$. In one variable the mean of $e^t$ at the centres is a geometric sum, and the error of the grid rule in $d$ variables is

$$ \Big( \frac{1/(2k)}{\sinh(1/(2k))} \Big)^d - 1 . $$

The Halton rule takes the first $n$ Halton points in the first $d$ prime bases. Its error comes from the program `examples/C13/qmc`.

| $d$ | $n$ | Monte Carlo (RMSE) | grid | Halton |
| --- | --- | --- | --- | --- |
| 2 | $2^{10}$ | $1.29 \cdot 10^{-2}$ | $-8.14 \cdot 10^{-5}$ ($k = 32$) | $-2.58 \cdot 10^{-3}$ |
| 2 | $2^{20}$ | $4.03 \cdot 10^{-4}$ | $-7.95 \cdot 10^{-8}$ ($k = 1024$) | $-3.75 \cdot 10^{-6}$ |
| 5 | $2^{10}$ | $2.17 \cdot 10^{-2}$ | $-1.29 \cdot 10^{-2}$ ($k = 4$) | $-1.05 \cdot 10^{-2}$ |
| 5 | $2^{20}$ | $6.79 \cdot 10^{-4}$ | $-8.13 \cdot 10^{-4}$ ($k = 16$) | $-2.04 \cdot 10^{-5}$ |
| 10 | $2^{10}$ | $3.42 \cdot 10^{-2}$ | $-9.87 \cdot 10^{-2}$ ($k = 2$) | $-5.06 \cdot 10^{-2}$ |
| 10 | $2^{20}$ | $1.07 \cdot 10^{-3}$ | $-2.57 \cdot 10^{-2}$ ($k = 4$) | $-1.15 \cdot 10^{-4}$ |

In two dimensions the grid wins, since its error has the order $k^{-2} = n^{-1}$. In five and ten dimensions it has few points on each axis, and it loses to Monte Carlo at $n = 2^{20}$. From $n = 2^{10}$ to $n = 2^{20}$ the Halton error falls by a factor of about 690, 510 and 440 for $d = 2$, 5 and 10. This is not far from the factor $1024$ of a rate $n^{-1}$, while the Monte Carlo error falls by the factor 32. But at $n = 2^{10}$ in $d = 10$ the Halton rule is no better than Monte Carlo: its advantage needs enough points.

## The plan of the chapter

The table raises three questions: how to measure the evenness of a set of points (@sec:qmcd-discrepancy), how the error depends on it (@sec:qmcd-koksma), and how small it can be (@sec:qmcd-halton, @sec:qmcd-nets and @sec:qmcd-lower). @sec:qmcd-lattice turns to lattice rules for periodic functions, with an exact error formula. @sec:qmcd-randomized puts randomness back to get an error estimate, and @sec:qmcd-next explains why the method works in hundreds of dimensions on some integrands. A rule that averages $f$ over such deterministic points is a quasi-Monte Carlo rule; the old name is not exact, since nothing is random until @sec:qmcd-randomized.

::: check chk:qmcd-opening

1. How many distinct values of $x_1$ does the $k \times k$ grid of centres have, and how many does a set of $k^2$ independent uniform points have, with probability 1?
2. Use the formula for $\sigma_d$ to find the Monte Carlo RMSE for $d = 5$ and $n = 2^{14}$.
3. From the table, by what factor does the Halton error fall from $n = 2^{10}$ to $n = 2^{20}$ for $d = 5$? Which power of $n$ does that suggest?
:::
