---
title: Points that spread out
---

The crude Monte Carlo estimator of Chapter 1 has the root mean square error $\sigma/\sqrt{n}$ in every dimension. Its weak point is visible in a picture: independent points form clumps and leave holes. This chapter replaces the random points by points that are chosen to fill the cube evenly, and asks how much the error then falls.

## Three sets of 256 points

@fig:qmcd-opening shows three sets of 256 points in the unit square. The first set is uniform and independent, drawn with the seed $(2026, 51)$. The second is the grid of the centres $((i + \frac{1}{2})/16, (j + \frac{1}{2})/16)$. The third is the set of the first 256 Halton points, which @sec:qmcd-halton defines.

::: figure fig:qmcd-opening {fig=c13-qmcd-opening width=0.95}
Three sets of 256 points in the unit square. Left: independent uniform points, with clumps and holes. Middle: the $16 \times 16$ grid of centres, which has only 16 distinct values in each coordinate. Right: the first 256 Halton points in the bases 2 and 3.
:::

The random points have clumps and holes. The grid has no holes, but it has only 16 different values in each coordinate, so a function that depends only on $x_1$ sees only 16 points. The Halton points have no large holes, and their 256 values of $x_1$ are all different. @sec:qmcd-discrepancy measures this with a number, the star discrepancy $D^*_n$. For these three sets the program gives $D^*_{256} = 0.0736$ for the random points, $0.0615$ for the grid and $0.0188$ for the Halton points.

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

In two dimensions the grid wins, because its error has the order $k^{-2} = n^{-1}$ there. In five and ten dimensions the grid has only a few points on each axis, and it loses to Monte Carlo at $n = 2^{20}$. From $n = 2^{10}$ to $n = 2^{20}$ the Halton error falls by a factor of about 690 in $d = 2$, 510 in $d = 5$ and 440 in $d = 10$. A rate $n^{-1}$ would give the factor $2^{10} = 1024$. The Monte Carlo error gains only the factor $\sqrt{2^{10}} = 32$. At $n = 2^{10}$ in $d = 10$, the Halton rule is no better than Monte Carlo. Its advantage needs enough points, and the theory of this chapter says how many.

## The plan of the chapter

The table raises three questions.

1. How do we measure how evenly a set of points fills the cube? @sec:qmcd-discrepancy defines the star discrepancy and the $L^2$ discrepancy.
2. How does the error of the rule depend on that measure? @sec:qmcd-koksma proves the inequality of Koksma and Hlawka, $\lvert Q_n(f) - \pi(f) \rvert \le V_{\mathrm{HK}}(f) D^*_n$.
3. How small can the discrepancy be? @sec:qmcd-halton and @sec:qmcd-nets build points with $D^*_n = O((\log n)^d/n)$, and @sec:qmcd-lower proves that no set does much better.

@sec:qmcd-lattice turns to lattice rules for periodic functions, where the error has an exact formula in Fourier coefficients. @sec:qmcd-randomized puts randomness back, so that we get unbiased estimates with an error estimate. @sec:qmcd-next explains why the method works in hundreds of dimensions on some integrands, although the bounds in $(\log n)^d$ are useless there.

A rule that averages $f$ over deterministic points chosen in this way is a quasi-Monte Carlo rule. The name is old and not exact: nothing in the points is random until @sec:qmcd-randomized.

::: check chk:qmcd-opening

1. How many distinct values of $x_1$ does the $k \times k$ grid of centres have, and how many does a set of $k^2$ independent uniform points have, with probability 1?
2. Use the formula for $\sigma_d$ to find the Monte Carlo RMSE for $d = 5$ and $n = 2^{14}$.
3. From the table, by what factor does the Halton error fall from $n = 2^{10}$ to $n = 2^{20}$ for $d = 5$? Which power of $n$ does that suggest?
:::
