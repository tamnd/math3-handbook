---
title: From the recurrence back to the measure
---

A measure gives two sequences, $a_n > 0$ and $b_n \in \mathbb{R}$. Now we go the other way. We choose any such sequences and ask for a measure. The Gauss rules show how to find it. The rule with $N$ nodes comes from the matrix $J_N$ only, and it is itself a measure with $N$ point masses. If we let $N \to \infty$, the point masses should approach the measure that we look for. For this limit we need a lemma of compactness.

## A lemma of selection

::: lemma lem:opol-selection (Selection) {lean="none: we found no selection theorem for monotone functions in Mathlib"}
Let $C \ge 0$, and let $F_1, F_2, \dots$ be nondecreasing functions from $\mathbb{R}$ to $[-C, C]$. Then some subsequence converges at each point of $\mathbb{R}$. The limit is a nondecreasing function from $\mathbb{R}$ to $[-C, C]$.
:::

::: proof
The last sentence is clear for each limit. By @prop:asc-diagonal there is a subsequence that converges at all rational points. We call it $(F_k)$ again, and we call its limit $G \colon \mathbb{Q} \to [-C, C]$. For real $x$ let
$$ H(x) = \sup \{ G(q) : q \in \mathbb{Q}, \; q < x \} . $$
The function $H$ is nondecreasing.

*Points of continuity.* Let $H$ be continuous at $x$ and let $\varepsilon > 0$. There is a $\delta > 0$ with $H(x - \delta) \ge H(x) - \varepsilon$ and $H(x + \delta) \le H(x) + \varepsilon$. We choose rational numbers $q \in (x - \delta, x)$ and $r \in (x, x + \delta)$. Then $G(q) \ge H(x - \delta) \ge H(x) - \varepsilon$ and $G(r) \le H(x + \delta) \le H(x) + \varepsilon$. From $F_k(q) \le F_k(x) \le F_k(r)$ we see that all limit points of the sequence $(F_k(x))$ lie in $[H(x) - \varepsilon, H(x) + \varepsilon]$. So $F_k(x) \to H(x)$.

*The other points.* A monotone function has at most countably many points of discontinuity (@prop:monotone-discontinuities-countable). We apply @prop:asc-diagonal again, to $(F_k)$ and to this countable set of points. The new subsequence converges at these points too.
:::

If the functions are given only on $[0, \infty)$, we extend each of them by the constant $F_n(0)$ to the left. So the lemma holds for nondecreasing functions on $[0, \infty)$ as well. Chapter 10 uses it in this form.

## Favard's theorem

::: theorem thm:opol-favard (Favard) {lean="none: Mathlib has no orthogonal polynomials of a measure"}
Let $b_0, b_1, \dots$ be real and let $a_1, a_2, \dots$ be positive. Let $p_{-1} = 0$, $p_0 = 1$, and let $p_1, p_2, \dots$ be the polynomials with
$$ a_{n+1} \, p_{n+1}(x) = (x - b_n) \, p_n(x) - a_n \, p_{n-1}(x) \qquad (n \ge 0) . $$ {#eq:opol-favard}

1. There is a measure $\mu$ with the two properties of @sec:opol-recurrence and $\mu(\mathbb{R}) = 1$ such that $p_0, p_1, \dots$ are its orthonormal polynomials.
2. If $a_n \le A$ and $|b_n| \le B$ for all $n$, then there is only one such measure. Its support is contained in $[-L, L]$ with $L = B + 2A$.
:::

This is **Favard's theorem**. The proof constructs measures $\mu_N$ with finitely many points. Then it shows that they have a limit and that no mass and no moment is lost.

::: proof
By @eq:opol-favard the polynomial $p_n$ has the degree $n$ and the first coefficient $1/(a_1 \cdots a_n) > 0$.

*The measures $\mu_N$.* Let $N \ge 1$ and let $J = J_N$ be the matrix of @eq:opol-jacobi-matrix. It is real and symmetric, so $J = Q \Lambda Q^T$ with an orthogonal matrix $Q$ and a diagonal matrix $\Lambda$ with the entries $t_1, \dots, t_N$ (@thm:spectral-real). Let $\mu_N$ have the mass $Q_{1k}^2$ at $t_k$ for $k = 1, \dots, N$, where masses at equal points add up. Then for each polynomial $f$
$$ \int f \, d\mu_N = \sum_{k=1}^N Q_{1k}^2 \, f(t_k) = e_1^T \, f(J) \, e_1 . $$ {#eq:opol-spectral-measure}
In particular $\mu_N(\mathbb{R}) = 1$. We claim that $p_j(J) \, e_1 = e_{j+1}$ for $0 \le j \le N - 1$. This is true for $j = 0$. If it is true up to $j \le N - 2$, then $J e_{j+1} = a_j e_j + b_j e_{j+1} + a_{j+1} e_{j+2}$, without the first term for $j = 0$. With @eq:opol-favard we get $a_{j+1} \, p_{j+1}(J) \, e_1 = J e_{j+1} - b_j e_{j+1} - a_j e_j = a_{j+1} e_{j+2}$. This proves the claim. Since $p_i(J)$ is symmetric,
$$ \int p_i \, p_j \, d\mu_N = (p_i(J) e_1)^T (p_j(J) e_1) = \begin{cases} 1 & \text{if } i = j , \\ 0 & \text{if } i \ne j , \end{cases} \qquad (0 \le i, j \le N - 1) . $$ {#eq:opol-orth-finite}

*The moments.* We write $x^m = \sum_{j=0}^m c_{mj} \, p_j$. If $N \ge m + 1$, then @eq:opol-orth-finite with $i = 0$ gives $\int x^m \, d\mu_N = c_{m0}$. This number does not depend on $N$. We call it $s_m$.

*The limit.* Let $F_N(x) = \mu_N((-\infty, x])$. By @lem:opol-selection a subsequence converges at each point to a nondecreasing function $G$ with values in $[0, 1]$. From now on $N$ runs through this subsequence. The function $F(x) = \lim_{y \to x+} G(y)$ is nondecreasing and right continuous, and $F = G$ at each point at which $G$ is continuous. Let $E$ be the set of these points. The complement of $E$ is countable. By @thm:omeas-stieltjes there is a Borel measure $\mu$ with $\mu((c, d]) = F(d) - F(c)$ for $c < d$. So
$$ \mu_N((c, d]) \to \mu((c, d]) \qquad \text{for } c < d \text{ in } E . $$ {#eq:opol-interval-limit}

*The mass.* Let $R > 0$ and $N \ge 3$. By the inequality of Markov (@prop:lint-markov) $\mu_N(\{ |x| \ge R \}) \le s_2/R^2$. So $\mu_N((-R, R]) \ge 1 - s_2/R^2$. For $\pm R \in E$ the limit gives $1 \ge \mu((-R, R]) \ge 1 - s_2/R^2$. As $R \to \infty$ we get $\mu(\mathbb{R}) = 1$.

*The moments of the limit.* Fix $m \ge 0$. Let $R \ge 1$ with $\pm R \in E$, and let $\varepsilon > 0$. We choose points $-R = t_0 < t_1 < \dots < t_l = R$ in $E$ such that $x^m$ changes by at most $\varepsilon$ on each interval $(t_{i-1}, t_i]$. Let $g$ be the step function with the value $t_i^m$ on $(t_{i-1}, t_i]$. By @eq:opol-interval-limit $\int g \, d\mu_N \to \int g \, d\mu$, and $g$ differs from $x^m$ by at most $\varepsilon$ on $(-R, R]$. Since $\varepsilon$ was arbitrary,
$$ \int_{(-R, R]} x^m \, d\mu_N \to \int_{(-R, R]} x^m \, d\mu . $$ {#eq:opol-truncated}
For $|x| \ge R \ge 1$ we have $|x|^m \le x^{2m+2}/R$. So for $N \ge 2m + 3$ the integral on the left differs from $s_m$ by at most $s_{2m+2}/R$. In the limit
$$ \Big| \int_{(-R, R]} x^m \, d\mu - s_m \Big| \le \frac{s_{2m+2}}{R} . $$
For even $m$ and $R \to \infty$ this shows that $\int x^m \, d\mu = s_m < \infty$ (@thm:mct-monotone). So $\int |x|^m \, d\mu < \infty$ for all $m$, and then $R \to \infty$ gives $\int x^m \, d\mu = s_m$ for all $m$.

*The end of part 1.* For each polynomial $p$ we have $\int p \, d\mu = \int p \, d\mu_N$ for all large $N$. So by @eq:opol-orth-finite the $p_j$ are orthonormal for $\mu$. The support of $\mu$ is infinite. For if it had $M$ points, there would be a polynomial $q \ne 0$ of degree $M$ that vanishes on it. With $q = \sum c_j \, p_j$ we would get $0 = \int q^2 \, d\mu = \sum c_j^2 > 0$. So $\mu$ has the two properties, and by @thm:opol-recurrence the $p_j$ are its orthonormal polynomials.

*Part 2.* Let $\nu$ be any measure as in part 1. As $\int p_j \, d\nu = \int p_0 \, p_j \, d\nu = 0$ for $j \ge 1$, its moments are the numbers $s_m = c_{m0}$. By @eq:opol-spectral-measure $s_m = e_1^T J_N^m e_1$ for large $N$. The matrix $J_N$ is the sum of a diagonal matrix and of two matrices that shift the entries of a vector and multiply them by the numbers $a_n$. So $|J_N v| \le (B + A + A) |v|$ for each vector $v$, and $|s_m| \le L^m$. Let $r > L$. Then for all $k$
$$ \nu(\{ |x| \ge r \}) \le \frac{s_{2k}}{r^{2k}} \le \Big( \frac Lr \Big)^{2k} . $$
As $k \to \infty$, $\nu(\{ |x| \ge r \}) = 0$. So the support of $\nu$ is contained in $[-L, L]$.

Now let $\mu$ and $\nu$ be two such measures. They have the same moments, so they give the same integral to each polynomial. By the theorem of Weierstrass (@thm:weierstrass-approximation) they give the same integral to each continuous function on $[-L, L]$. Let $c \in \mathbb{R}$, and let $f_\delta$ be 1 on $(-\infty, c]$, 0 on $[c + \delta, \infty)$ and linear between. As $\delta \to 0$, dominated convergence (@thm:mct-dominated) gives $\mu((-\infty, c]) = \nu((-\infty, c])$. By @thm:omeas-stieltjes $\mu = \nu$.
:::

The measure $\mu_N$ is nothing new. By @eq:opol-orth-finite it integrates all products $p_i \, p_j$ with $i, j \le N - 1$ as $\mu$ does, and its points are the zeros of $p_N$ (@prop:opol-jacobi-matrix). It is the Gauss rule of $\mu$ with $N$ nodes.

## Different measures with the same moments

For unbounded sequences the measure need not be unique. Stieltjes found the following example.

::: proposition prop:opol-stieltjes (The example of Stieltjes) {lean="none: Mathlib has no example of an indeterminate moment problem"}
For $-1 \le \varepsilon \le 1$ let
$$ w_\varepsilon(x) = x^{-\ln x} \big( 1 + \varepsilon \sin(2\pi \ln x) \big) \qquad (x > 0) . $$ {#eq:opol-stieltjes}
Then $w_\varepsilon \ge 0$, and for each integer $n \ge 0$ and each $\varepsilon$
$$ \int_0^\infty x^n \, w_\varepsilon(x) \, dx = \sqrt\pi \; e^{(n+1)^2/4} . $$ {#eq:opol-stieltjes-moments}
:::

::: proof
We substitute $x = e^t$. Then $x^{-\ln x} = e^{-t^2}$ and $dx = e^t \, dt$, and the integral is
$$ \int_{-\infty}^\infty e^{(n+1)t - t^2} \big( 1 + \varepsilon \sin(2\pi t) \big) \, dt . $$
Now let $t = s + \frac{n+1}{2}$. The exponent becomes $-s^2 + \frac{(n+1)^2}{4}$, and $\sin(2\pi t) = \sin(2\pi s + (n+1)\pi) = (-1)^{n+1} \sin(2\pi s)$. The function $e^{-s^2} \sin(2\pi s)$ is odd, so its integral is 0. The rest is the Gaussian integral (@thm:gaussian-integral).
:::

@fig:opol-stieltjes shows two of these weights. They look different, but no polynomial can see the difference. All the measures $w_\varepsilon(x) \, dx$ have the same polynomials $p_n$, the same numbers $a_n$ and $b_n$, and the same Gauss rules. Here $a_1 = 1.705$, $a_2 = 5.875$, $a_3 = 17.70$, $a_4 = 50.77$ and $a_5 = 142.2$, and the quotients fall toward $e$. So the sequence is not bounded, and part 2 of @thm:opol-favard does not apply.

::: figure fig:opol-stieltjes {fig=n23-opol-stieltjes width=0.85}
The weights $w_0(x) = x^{-\ln x}$ and $w_1(x) = w_0(x) (1 + \sin(2\pi \ln x))$ for $0 < x \le 6$. They have the same moments of all orders.
:::

The **moment problem** asks for all measures with given moments $s_0, s_1, s_2, \dots$. We can now say when there is one with an infinite support. If $\mu$ is such a measure, then
$$ \sum_{i,j=0}^N s_{i+j} \, c_i \, c_j = \int \Big( \sum_{i=0}^N c_i x^i \Big)^2 d\mu > 0 $$ {#eq:opol-moment-condition}
for all $N$ and all real numbers $c_0, \dots, c_N$ that are not all 0. This condition is also sufficient. It says that $\langle x^i, x^j \rangle = s_{i+j}$ defines an inner product on the polynomials. The algebra of @sec:opol-recurrence uses only this inner product, so it gives polynomials $p_n$ and a recurrence with $a_n > 0$. @thm:opol-favard gives a measure with these polynomials up to the factor $\sqrt{s_0}$, and $s_0$ times this measure has the moments $s_n$. The problem is called *determinate* if there is only one measure, and *indeterminate* if there are more. By @prop:opol-stieltjes the numbers $e^{(n+1)^2/4}$ give an indeterminate problem. A bounded recurrence gives a determinate one. The condition $\sum \frac{1}{a_n} = \infty$ is also sufficient for this, and @exr:opol-carleman proves it.

::: check chk:opol-favard
1. Which measure belongs to $b_n = 0$ for all $n$, $a_1 = \frac{1}{\sqrt2}$ and $a_n = \frac12$ for $n \ge 2$? Is it the only one?
2. In the proof of @thm:opol-favard, why is it not enough that $\int f \, d\mu_N \to \int f \, d\mu$ for continuous functions $f$ that vanish outside a bounded interval? What does the bound $s_{2m+2}/R$ add?
3. Let $f(x) = \sin(2\pi \ln x)$. Do the Gauss rules of $w_0(x) \, dx$ and of $w_1(x) \, dx$ with $n$ nodes both converge to the integral of $f$ for their weight?
:::
