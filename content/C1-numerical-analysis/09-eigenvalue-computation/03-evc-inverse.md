---
title: Inverse iteration and the Rayleigh quotient iteration
---

The power method finds only the eigenvalue of largest size, and slowly if $\lambda_2$ is close in size. A shift and an inverse repair both faults. If $A v = \lambda v$ and $\sigma$ is not an eigenvalue, then $(A - \sigma I)^{-1} v = (\lambda - \sigma)^{-1} v$. The eigenvalue of $A$ nearest to $\sigma$ becomes the dominant eigenvalue of $(A - \sigma I)^{-1}$, and it becomes more dominant as $\sigma$ comes closer.

## Inverse iteration

**Inverse iteration** is the power method applied to $(A - \sigma I)^{-1}$ (@alg:inverse-iteration). We factor $A - \sigma I = PLU$ once, by Chapter 7, and each step solves two triangular systems:

```go file=examples/C1/eigen/eigen.go region=inverse
y := luSolve(b, p, x) // solve (A - sigma I) y = x_k
x = unit(y)           // x_{k+1} = y / ||y||
rq = append(rq, Rayleigh(A, x))
```

::: proposition prop:evc-inverse-rate (Rate of inverse iteration) {lean="none: the proof needs the expansion of the iterates in a basis of eigenvectors and bounds of the angles, and it is long"}
Let $A$ be diagonalizable, let $\lambda_j$ be the eigenvalue nearest to $\sigma$ and $\lambda_k$ the next nearest, with $\lvert \lambda_j - \sigma \rvert < \lvert \lambda_k - \sigma \rvert$, and let $x_0$ have a nonzero component along $v_j$. Then inverse iteration converges to the line of $v_j$, with
$$ \sin \angle(x_m, v_j) \le C \, \Bigl\lvert \frac{\lambda_j - \sigma}{\lambda_k - \sigma} \Bigr\rvert^{m} . $$ {#eq:evc-inverse-rate}
If $A$ is real symmetric, the bound @eq:evc-power-tan holds for the tangent with this ratio, and the Rayleigh quotient error falls by its square.
:::

::: proof
The matrix $(A - \sigma I)^{-1}$ has the eigenvectors of $A$ and the eigenvalues $(\lambda_i - \sigma)^{-1}$. The largest in size is $(\lambda_j - \sigma)^{-1}$, and the next is $(\lambda_k - \sigma)^{-1}$; their ratio is the ratio of the statement. Apply @thm:evc-power-rate, and for the quotient @thm:evc-rayleigh-symmetric.
:::

@fig:evc-inverse draws the ratio against $\sigma$ for a matrix with the eigenvalues 1, 2 and 4. It is zero at each eigenvalue and 1 halfway between two of them. A shift within a tenth of the gap gives a factor of about 0.1 per step.

::: figure fig:evc-inverse {fig=c1-evc-inverse width=0.8}
The rate $\lvert \lambda_j - \sigma \rvert / \lvert \lambda_k - \sigma \rvert$ of inverse iteration against the shift $\sigma$, for the eigenvalues 1, 2 and 4 (accent dots). The hollow dots are rates measured from runs of inverse iteration at $\sigma = 0.3, 1.8, 2.6, 4.5$.
:::

## The nearly singular solve

A good shift makes $A - \sigma I$ nearly singular, and Chapter 7 warns that such systems are solved with a large error. Here the error does no harm. The solution $y$ of $(A - \sigma I) y = x$ has the component $c_j / (\lambda_j - \sigma)$ along $v_j$, which is large, and the others are of normal size. Backward stability of the solver (@thm:dls-wilkinson) says that the computed $\hat y$ solves $(A + E - \sigma I) \hat y = x$ exactly, with $\lVert E \rVert$ of order $u \lVert A \rVert$ when the growth is modest. So $\hat y$ is an exact step of inverse iteration for $A + E$. The large error in $\hat y$ lies along the direction of $v_j$, and it changes the length of $\hat y$, not its direction [@wilkinson1965]. Since only the direction counts, the step is as good as an exact one, and an eigenvalue known to full accuracy gives its eigenvector in one or two steps (@exr:evc-inverse-exact).

## The Rayleigh quotient iteration

Inverse iteration with a fixed shift converges linearly. The best shift is the eigenvalue itself, and the best estimate of it at hand is the Rayleigh quotient of the current vector. The **Rayleigh quotient iteration** changes the shift at each step:

```go file=examples/C1/eigen/eigen.go region=rqi
s := Rayleigh(A, x) // the shift is the Rayleigh quotient of x_k
sigma = append(sigma, s)
b := shifted(A, s)
p := lu(b)
x = unit(luSolve(b, p, x)) // x_{k+1} solves (A - sigma_k I) y = x_k, scaled
```

Each step needs a new factorization, which costs $\frac{2}{3} n^{3}$ flops for a dense matrix but only $O(n)$ for a tridiagonal one. For symmetric matrices the convergence is cubic.

::: theorem thm:evc-rqi-cubic (Cubic convergence of the Rayleigh quotient iteration) {lean="none: the proof is long: a bound of the Rayleigh quotient and an induction on the angles of the iterates"}
Let $A$ be real symmetric with a simple eigenvalue $\lambda_j$, unit eigenvector $v_j$, and gap $g = \min_{i \ne j} \lvert \lambda_i - \lambda_j \rvert$, and let $M = 2(\lambda_{\max} - \lambda_{\min})/g$. Let $\theta_k = \angle(x_k, v_j)$ for the iterates of the Rayleigh quotient iteration, and suppose $M \tan^{2} \theta_0 < 1$. Then every shift $\sigma_k$ lies within $g/2$ of $\lambda_j$, and as long as no $\sigma_k$ equals $\lambda_j$,
$$ \tan \theta_{k + 1} \le M \tan^{3} \theta_k . $$ {#eq:evc-rqi-cubic}
:::

::: proof
Write $x_k = \sum_i c_i v_i$ with $\lVert x_k \rVert = 1$, and assume $M \tan^{2} \theta_k < 1$. By @thm:evc-rayleigh-symmetric,
$$ \lvert \sigma_k - \lambda_j \rvert \le (\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta_k \le \tfrac{g}{2} M \tan^{2} \theta_k < \tfrac{g}{2} , $$
so $\lvert \lambda_i - \sigma_k \rvert \ge g/2$ for $i \ne j$. The next vector is a multiple of $\sum_i c_i (\lambda_i - \sigma_k)^{-1} v_i$, so
$$ \tan \theta_{k + 1} = \frac{\bigl( \sum_{i \ne j} c_i^{2} (\lambda_i - \sigma_k)^{-2} \bigr)^{1/2}}{\lvert c_j \rvert \, \lvert \lambda_j - \sigma_k \rvert^{-1}} \le \frac{\lvert \lambda_j - \sigma_k \rvert}{g/2} \tan \theta_k \le \frac{2 (\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta_k}{g} \tan \theta_k , $$
which is at most $M \tan^{3} \theta_k$. Then $M \tan^{2} \theta_{k + 1} \le (M \tan^{2} \theta_k)^{3} < 1$, and induction on $k$ completes the proof.
:::

Ostrowski proved the cubic rate in a series of papers that began in 1957 [@ostrowski1957]. So the number of correct digits of the vector triples at each step, and those of the eigenvalue, which has twice as many, triple too. @fig:evc-rqi compares the two methods on a tridiagonal $5 \times 5$ matrix. Inverse iteration with the fixed shift $2.6$ gains a factor of 4 per step in the eigenvalue. The Rayleigh quotient iteration needs two steps to find the right eigenvalue and then reaches full accuracy in three more.

::: figure fig:evc-rqi {fig=c1-evc-rqi width=0.8}
The error $\lvert R(x_k) - 3 \rvert$ for the tridiagonal matrix with diagonal $1, \dots, 5$ and off-diagonal 1, from $x_0 = (1, 1, 0, 0, 0)$. Black: inverse iteration with $\sigma = 2.6$, rate $(0.4/0.81)^{2} \approx 0.25$. Accent: the Rayleigh quotient iteration; the hollow dot means that the error is 0 in floating point.
:::

For a nonsymmetric matrix the Rayleigh quotient is accurate only to first order, and the iteration converges quadratically near a simple eigenvalue. The theorem is local. From a poor start the iteration converges for almost every $x_0$, but to an eigenvalue that is hard to predict [@parlett1998].

::: pitfall pit:evc-rqi-target
Do not use the Rayleigh quotient iteration to find a particular eigenvalue from a rough start. It may converge fast to a different one. Run a few steps of inverse iteration with a fixed shift near the target first, or use bisection (Section 5) to locate it.
:::

::: check chk:evc-inverse
1. The eigenvalues are $1, 2, 4$ and $\sigma = 2.2$. Which eigenvector does inverse iteration find, and at what rate?
2. Why is it harmless that $A - \sigma I$ is ill conditioned in inverse iteration?
3. In the Rayleigh quotient iteration $\tan\theta_0 = 10^{-2}$ and $M = 10$. Bound $\tan\theta_2$.
:::
