---
title: The zeta function
---

The numbers $N_n$ of points with $f^n(x) = x$ form a sequence, one number for each $n$. Artin and Mazur packed the sequence into one power series, as Riemann's zeta function packs the primes. For a subshift of finite type the series is the inverse of a polynomial, so finitely many numbers decide all the counts.

## The zeta function of a map

::: definition def:symb-zeta (Zeta function)
Let $f$ be a map with finitely many points $x$ with $f^n(x) = x$ for each $n \ge 1$, and let $N_n$ be their number. The **Artin-Mazur zeta function** of $f$ is the power series
$$ \zeta_f(t) = \exp \Big( \sum_{n = 1}^{\infty} \frac{N_n}{n}\, t^n \Big) . $$ {#eq:symb-zeta}
:::

The series is a formal power series in $t$, and it converges near $0$ when $N_n$ grows at most exponentially. For the full shift on $N$ symbols, $N_n = N^n$ by @thm:symb-shift, and
$$ \zeta(t) = \exp \Big( \sum_{n \ge 1} \frac{(Nt)^n}{n} \Big) = \exp\big( -\log(1 - Nt) \big) = \frac{1}{1 - Nt} \qquad \Big( |t| < \frac1N \Big) . $$
The same computation with the orbits in the place of the points gives a product. Let $O_d$ be the number of periodic orbits of prime period $d$. A point with $f^n(x) = x$ has a prime period $d$ that divides $n$, by @lem:orb-prime-period, so $N_n = \sum_{d \mid n} d\, O_d$, which is @eq:orb-divisor-sum counted by orbits. Then
$$ \sum_{n \ge 1} \frac{N_n}{n} t^n = \sum_{d \ge 1} O_d \sum_{k \ge 1} \frac{d\, t^{dk}}{dk} = - \sum_{d \ge 1} O_d \log(1 - t^d) , $$
and so
$$ \zeta_f(t) = \prod_{\gamma} \frac{1}{1 - t^{|\gamma|}} , $$ {#eq:symb-euler}
a product over the periodic orbits $\gamma$ of $f$, with $|\gamma|$ the number of points of $\gamma$. This is the analogue of Euler's product of the Riemann zeta function over the primes, with the periodic orbits in the place of the primes.

## Subshifts of finite type

::: theorem thm:symb-zeta (Bowen and Lanford)
Let $A$ be a matrix of $0$s and $1$s, with the largest size of an eigenvalue $\lambda$. The zeta function of the shift of $\Sigma_A$ is
$$ \zeta(t) = \frac{1}{\det(I - tA)} $$ {#eq:symb-zeta-det}
for $|t| < 1/\lambda$, and as formal power series. In particular it is the inverse of a polynomial of degree at most $N$.
:::

::: proof
Let $\lambda_1, \ldots, \lambda_N$ be the complex eigenvalues of $A$, with their multiplicities. Then $\operatorname{tr} A^n = \sum_k \lambda_k^n$, since the eigenvalues of $A^n$ are the numbers $\lambda_k^n$, and $\det(I - tA) = \prod_k (1 - \lambda_k t)$. By @thm:symb-trace, for $|t| < 1/\lambda$,
$$ \sum_{n \ge 1} \frac{\operatorname{tr} A^n}{n} t^n = \sum_{k = 1}^{N} \sum_{n \ge 1} \frac{(\lambda_k t)^n}{n} = - \sum_{k = 1}^{N} \log(1 - \lambda_k t) , $$
with the principal branch of the logarithm, since $|\lambda_k t| < 1$. Taking the exponential gives $\prod_k (1 - \lambda_k t)^{-1} = 1/\det(I - tA)$. Two power series that agree on a disc about $0$ have the same coefficients, so the identity holds also for the formal series.
:::

For the golden mean shift, $\det(I - tA) = 1 - t - t^2$, and
$$ \zeta(t) = \frac{1}{1 - t - t^2} = 1 + t + 2t^2 + 3t^3 + 5t^4 + 8t^5 + \cdots , $$
with the Fibonacci numbers as the coefficients. By @eq:symb-euler the coefficients also count the ways to write $n$ as a sum of the lengths of periodic orbits, with repetitions. The golden mean shift has one orbit of length $1$, one of length $2$ and one of length $3$, and $3 = 1 + 1 + 1 = 1 + 2 = 3$ in three ways. For the matrix $B$ of @eq:symb-matrix-b, $\det(I - tB) = 1 - t - t^3$, and the coefficients of $1/(1 - t - t^3)$ are $1, 1, 1, 2, 3, 4, 6, 9, \ldots$. @fig:symb-zeta compares the counts with the traces.

::: figure fig:symb-zeta {fig=n10-symb-zeta panels=1 width=0.8}
The numbers $N_n$ of points with $\sigma^n(s) = s$ in the shift of the matrix $B$ of @eq:symb-matrix-b, for $n = 1, \ldots, 12$. The bars are $\operatorname{tr} B^n = 1, 1, 4, 5, 6, 10, 15, 21, 31, 46, 67, 98$, and the hollow dots are the counts of a search of all $3^n$ words. They satisfy $N_n = N_{n-1} + N_{n-3}$, and $\exp(\sum N_n t^n/n) = 1/(1 - t - t^3)$ up to $t^{12}$, in exact arithmetic. The dashed curve is $\lambda^n$ with $\lambda = 1.4656$.
:::

The theorem gives the numbers $N_n$ from the $N$ coefficients of $\det(I - tA)$, through the logarithmic derivative: $\sum_{n \ge 1} N_n t^{n-1} = -\frac{d}{dt} \log \det(I - tA)$. The function `Zeta` of the package `shift` goes the other way. It finds the coefficients of $\det(I - tA)$ from the first $N$ traces by Newton's identities, and inverts the polynomial as a power series.

For a Markov partition the zeta function of the subshift and the zeta function of the map differ on the small set where the coding is not one to one. For the tent map with the partition @eq:symb-tent-matrix, $\det(I - tM) = (1 - 2t)(1 + t)$, while the tent map itself has $N_n = 2^n$ and $\zeta_T(t) = 1/(1 - 2t)$. The factor $1/(1 + t)$ is the contribution of the fixed point $\frac23$, coded by the orbit $\{ \overline{23}, \overline{32} \}$ of length $2$ in place of an orbit of length $1$. By @eq:symb-euler it replaces $1/(1 - t)$ with $1/(1 - t^2)$, and $(1 - t)/(1 - t^2) = 1/(1 + t)$.

::: check chk:symb-zeta
1. Find the zeta function of the shift of $\Sigma_A$ with $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, from the definition and from @eq:symb-zeta-det.
2. A map has $\zeta_f(t) = 1/(1 - 3t)$. How many points of prime period $2$ does it have?
3. Find the first three coefficients of $1/(1 - t - t^3)$, and the orbits of the shift of $B$ that @eq:symb-euler uses for them.
:::
