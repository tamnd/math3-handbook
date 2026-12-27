---
title: Analytic kernels
---

A kernel with derivatives of every order has $n^r s_n \to 0$ for every $r$. If the kernel is analytic in $x$, we can say more. Then a series in Chebyshev polynomials converges like a geometric series, and its partial sums are degenerate kernels.

In this section $J = [-1, 1]$. The substitution $x = a + \frac{b - a}{2} (t + 1)$ brings each interval $[a, b]$ to this form, and it multiplies all singular values by one constant. For $\rho > 1$ let
$$ E_\rho = \Big\{ \frac12 \Big( w + \frac1w \Big) : 1 \le |w| < \rho \Big\} \subset \mathbb{C} . $$
For $w = r e^{i \theta}$ the point $\frac12 (w + \frac1w)$ is $\frac12 (r + \frac1r) \cos\theta + \frac{i}{2} (r - \frac1r) \sin\theta$. So the circle $|w| = r$ goes to an ellipse with the foci $\pm 1$ and the half axes $\frac12 (r + \frac1r)$ and $\frac12 (r - \frac1r)$. Their sum is $r$. The unit circle goes to the interval $[-1, 1]$. So $E_\rho$ is the open region inside the ellipse with the sum $\rho$ of the half axes, as in @fig:hske-ellipse.

::: figure fig:hske-ellipse {fig=n24-hske-ellipse width=0.72}
The regions $E_\rho$ for $\rho = 1.5$, $\rho = 2$ and $\rho = 1 + \sqrt2$, with their common foci $-1$ and $1$. The points $\pm i$ are on the boundary of the largest region. They are the poles of $\frac{1}{1 + x^2}$.
:::

::: theorem thm:hske-analytic (Singular values of analytic kernels) {lean="none: the library has no singular values of integral operators"}
Let $\rho > 1$, and let $k$ be a measurable function on $[-1, 1] \times I$. Suppose that for almost every $y \in I$ the function $x \mapsto k(x, y)$ is the restriction to $[-1, 1]$ of a holomorphic function on $E_\rho$, and that this function has a modulus of at most $M(y)$ there, with $M \in L^2(I)$. Then
$$ s_n(K) \le \frac{2 \sqrt2 \, \rho^2}{\rho - 1} \, \lVert M \rVert_{L^2(I)} \, \rho^{-n} \qquad (n \ge 1) . $$ {#eq:hske-analytic-bound}
:::

::: proof
The plan: we bound the Chebyshev coefficients of $k(\cdot, y)$ by a Laurent series, cut the series after $N$ terms, and use the best approximation.

*Step 1: the coefficients.* Fix a $y$ as in the hypothesis, and write $k(z, y)$ for the value of the continuation at $z \in E_\rho$. The function $F(w) = k(\frac12 (w + \frac1w), y)$ is holomorphic in the ring $\frac1\rho < |w| < \rho$, $|F| \le M(y)$, and $F(\frac1w) = F(w)$. By @thm:laur-laurent $F(w) = \sum_{n \in \mathbb{Z}} c_n w^n$, and since the coefficients are unique, $c_{-n} = c_n$. The integral formula for $c_n$ on the circle $|w| = r$ gives $|c_n| \le M(y) r^{-n}$ for each $r < \rho$. So $|c_n| \le M(y) \rho^{-n}$ for $n \ge 0$.

Put $w = e^{i\theta}$ and $x = \cos\theta$. The Chebyshev polynomial $T_n$ satisfies $T_n(\cos\theta) = \cos n\theta$ (@def:sw-chebyshev-polynomial). So
$$ k(x, y) = c_0 + \sum_{n \ge 1} c_n (e^{i n \theta} + e^{-i n \theta}) = c_0 + \sum_{n \ge 1} 2 c_n T_n(x) \qquad (-1 \le x \le 1) . $$ {#eq:hske-chebyshev}

*Step 2: measurability.* The $c_n$ depend on $y$. Since $F(e^{i\theta})$ is even in $\theta$, $c_n(y) = \frac1\pi \int_0^\pi k(\cos\theta, y) \cos n\theta \, d\theta$. The function $(\theta, y) \mapsto k(\cos\theta, y)$ is measurable, and it is bounded by $M(y)$. So $c_n$ is measurable by Fubini's theorem, and $|c_n| \le M \rho^{-n}$ gives $c_n \in L^2(I)$.

*Step 3: cut the series.* Let $N \ge 0$, and let $h$ be the sum of the terms of @eq:hske-chebyshev with $n \le N - 1$. This is a degenerate kernel of rank at most $N$. Since $|T_n| \le 1$ on $[-1, 1]$, for $N \ge 1$
$$ |k(x, y) - h(x, y)| \le \sum_{n \ge N} 2 M(y) \rho^{-n} = \frac{2 \rho}{\rho - 1} \, M(y) \, \rho^{-N} , $$
and for $N = 0$ this holds also, since $|k| \le M(y)$. We integrate the square over $[-1, 1] \times I$. By part 1 of @lem:hske-approximation-numbers
$$ s_{N+1}(K) \le \lVert K - H \rVert \le \lVert k - h \rVert \le \sqrt2 \, \frac{2 \rho}{\rho - 1} \, \lVert M \rVert \, \rho^{-N} . $$
With $n = N + 1$ this is @eq:hske-analytic-bound.
:::

The number $\rho$ is a distance: it says how far the nearest singularity of $x \mapsto k(x, y)$ is from the interval, measured with ellipses.

::: example ex:hske-pole (A kernel with poles)
Let $k(x, y) = \frac{1}{1 + (x - y)^2}$ on $[-1, 1]^2$. As a function of $x$ it has the poles $y \pm i$. The region $E_{1 + \sqrt2}$ has the vertical half axis $\frac12 \big( 1 + \sqrt2 - \frac{1}{1 + \sqrt2} \big) = 1$, so it contains none of the poles. For each $\rho < 1 + \sqrt2 = 2.414$ the closure of $E_\rho$ is a compact set in $E_{1 + \sqrt2}$. There $|k(z, y)|$ has a bound that does not depend on $y$. So $s_n = O(\rho^{-n})$ for each $\rho < 2.414$. The computed values are

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $s_n$ | 1.4250 | 0.4106 | 0.1186 | 0.03305 | 0.009272 | 0.002566 | 0.000714 |

The quotients $s_n / s_{n+1}$ are about $3.6$. The theorem gives an upper bound, and here the numbers fall faster. One reason is that the proof uses $k$ only as an analytic function of $x$, but this kernel is analytic also in $y$.
:::

If $x \mapsto k(x, y)$ is an entire function for almost every $y$, and its supremum on each $E_\rho$ is in $L^2(I)$ as a function of $y$, then the theorem holds for all $\rho$. So $s_n$ falls faster than each geometric sequence. We can then choose $\rho$ for each $n$ in a good way.

::: example ex:hske-entire (The kernels $e^{cxy}$ and $e^{-(x-y)^2}$)
Let $c > 0$ and $k(x, y) = e^{cxy}$ on $[0, 1]^2$. With $x = \frac12 (1 + z)$ and $z \in E_\rho$ we have $\operatorname{Re} x \le \frac12 + \frac14 (\rho + \frac1\rho)$. So $|k| \le M = e^{c/2 + c\rho/4 + c/(4\rho)}$ for all $y \in [0, 1]$. In step 3 of the proof the interval has now the length 1, so the factor $\sqrt2$ is not there, and
$$ s_n \le \frac{2 \rho^2}{\rho - 1} \, e^{c/2 + c/(4\rho)} \cdot e^{c\rho/4} \rho^{-n} . $$
The product $e^{c\rho/4} \rho^{-n}$ is smallest for $\rho = \frac{4n}{c}$, which we can take for $n > \frac c4$. Then it is $\big( \frac{4n}{ec} \big)^{-n}$, so the bound has the factor $n^{-n}$.

Now $e^{-(x - y)^2} = e^{-x^2} e^{2xy} e^{-y^2}$. So the Gaussian operator is $G = R T R$, where $T$ has the kernel $e^{2xy}$, and $R$ is the multiplication by $e^{-x^2}$, with norm at most 1. Part 4 of @lem:hske-approximation-numbers gives $s_n(G) \le s_n(T)$. This is the answer to the question at the start of the chapter: the Gaussian kernel is entire in $x$, and $\min(x, y)$ has only one derivative in $L^2$.
:::

::: check chk:hske-analytic
1. What are the half axes of $E_2$, and which of the points $1.2$, $1.3$ and $0.8 i$ lie in $E_2$?
2. Let $k(x, y) = \frac{1}{x - y - 2}$ for $x \in [-1, 1]$ and $y \in [0, 1]$. For which $\rho$ does @thm:hske-analytic apply?
3. A kernel is a polynomial of degree 5 in $x$, with coefficients in $L^2(I)$. What can you say about $s_n$?
:::
