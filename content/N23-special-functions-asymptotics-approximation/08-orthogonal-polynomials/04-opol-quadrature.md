---
title: Gauss quadrature
---

## The rule

A rule with $n$ nodes replaces an integral by a finite sum, $\int f \, d\mu \approx \sum_{k=1}^n w_k f(x_k)$. It has $2n$ free numbers, the nodes and the weights. So we hope that it can be exact for the $2n$ powers $1, x, \dots, x^{2n-1}$. The division of @sec:opol-opening shows that this is possible, and that the nodes are the zeros of $p_n$. The Christoffel function gives the weights.

::: theorem thm:opol-gauss (The Gauss rule) {lean="none: Mathlib has no Gauss quadrature"}
Let $n \ge 1$, let $x_1 < \dots < x_n$ be the zeros of $p_n$, and let $w_k = \lambda_n(x_k) > 0$.

1. For each polynomial $f$ of degree at most $2n - 1$
$$ \int f \, d\mu = \sum_{k=1}^n w_k \, f(x_k) . $$ {#eq:opol-gauss}
2. No rule with $n$ real nodes and real weights is exact for all polynomials of degree at most $2n$. The weights may be negative here.
3. If a rule with $n$ different real nodes is exact for all polynomials of degree at most $2n - 1$, then it is the rule of part 1.
:::

::: proof
*Part 1.* Let $\ell_k$ be the polynomial of degree $n - 1$ with $\ell_k(x_k) = 1$ and $\ell_k(x_j) = 0$ for $j \ne k$. Let $\omega_k = \int \ell_k \, d\mu$. We divide $f$ by $p_n$. So $f = p_n \, g + r$ with polynomials $g$ and $r$ of a degree less than $n$. Then $\int p_n \, g \, d\mu = 0$ and $r = \sum_k r(x_k) \, \ell_k$, and
$$ \int f \, d\mu = \int r \, d\mu = \sum_{k=1}^n \omega_k \, r(x_k) = \sum_{k=1}^n \omega_k \, f(x_k) . $$
It remains to find $\omega_k$. Let $f(t) = K_n(x_k, t) \, \ell_k(t)$. Its degree is at most $2n - 2$. By @eq:opol-reproducing its integral is $\ell_k(x_k) = 1$. By the rule its integral is $\omega_k \, K_n(x_k, x_k)$. So $\omega_k = 1/K_n(x_k, x_k) = \lambda_n(x_k)$.

*Part 2.* Let $y_1, \dots, y_n$ be the nodes and let $f(x) = (x - y_1)^2 \cdots (x - y_n)^2$. The rule gives 0. The integral is positive, because $f \ge 0$ vanishes only at finitely many points of the support.

*Part 3.* Let $y_k$ be the nodes, $v_k$ the weights, and $q(x) = (x - y_1) \cdots (x - y_n)$. For each polynomial $g$ of a degree less than $n$ we have $\int q \, g \, d\mu = \sum v_k \, q(y_k) \, g(y_k) = 0$. So $q$ is orthogonal to all polynomials of a lower degree, and $q = p_n/\kappa_n$ as in the proof of uniqueness in @thm:opol-recurrence. So the nodes are the zeros of $p_n$, and the polynomials $\ell_k$ give $v_k = \omega_k$.
:::

This is the **Gauss rule of a measure** $\mu$ with $n$ nodes. With $f = 1$ we see that the weights have the sum $\mu(\mathbb{R})$. From @eq:opol-cd-diagonal with $n - 1$ in place of $n$ we get a second formula for them:
$$ w_k = \frac{1}{a_n \, p_n'(x_k) \, p_{n-1}(x_k)} . $$ {#eq:opol-weights}

All weights are positive. This is important in practice. If the values $f(x_k)$ have errors of size $\delta$, then the sum has an error of at most $\delta \, \mu(\mathbb{R})$. We also see why the Christoffel function of the Legendre weight is close to the distance of the zeros. In a good rule for $\int_{-1}^1 f \, dx$ each node stands for a small interval around it, and its weight is about the length of this interval.

::: example ex:opol-five-nodes (Five nodes)
For the Legendre weight and $n = 5$ the nodes and weights are

| $k$ | $x_k$ | $w_k$ |
|---|---|---|
| 1, 5 | $\pm 0.906179845939$ | $0.236926885056$ |
| 2, 4 | $\pm 0.538469310106$ | $0.478628670499$ |
| 3 | $0$ | $0.568888888889$ |

The weights have the sum 2. For $f(x) = e^x$ the rule gives an error of $8.2 \cdot 10^{-10}$. Two more nodes than in @sec:opol-opening made the error about 80000 times smaller.
:::

A Gauss rule belongs to a measure, and this is a chance. If an integrand has a difficult factor that is positive, we put this factor into the measure.

::: example ex:opol-singular (A singular factor)
Let $I = \int_{-1}^1 \frac{\cos x}{\sqrt{1 - x^2}} \, dx = \pi J_0(1) = 2.40393943$. The integrand is not bounded near $\pm 1$. The Legendre rule with 20 nodes gives $2.3581$, so not even two digits after the point are right. Now we take the measure $\frac{dx}{\sqrt{1 - x^2}}$ and $f(x) = \cos x$. The nodes are the zeros $\cos \frac{(2k-1)\pi}{2n}$ of $T_n$, and all weights are $\frac\pi n$ (@exr:opol-chebyshev-weights). For $n = 3$ the rule gives
$$ \frac\pi3 \Big( 1 + 2\cos \frac{\sqrt3}{2} \Big) = 2.40407099 . $$
Three nodes now give an error of $1.3 \cdot 10^{-4}$.
:::

## The error

For a smooth function there is an exact formula with one unknown point. The proof compares $f$ with a polynomial that has the same values and the same derivatives at the nodes.

::: theorem thm:opol-gauss-error (The error of the Gauss rule) {lean="none: Mathlib has no Gauss quadrature"}
Let the support of $\mu$ be contained in a bounded interval $[a, b]$. Let $f \colon [a, b] \to \mathbb{R}$ have $2n$ continuous derivatives. Then there is a $\xi \in [a, b]$ with
$$ \int f \, d\mu - \sum_{k=1}^n w_k \, f(x_k) = \frac{f^{(2n)}(\xi)}{(2n)! \; \kappa_n^2} . $$ {#eq:opol-gauss-error}
:::

::: proof
*The interpolation polynomial.* There is a polynomial $h$ of degree at most $2n - 1$ with $h(x_k) = f(x_k)$ and $h'(x_k) = f'(x_k)$ for $k = 1, \dots, n$. For consider the linear map that sends a polynomial $h$ of degree at most $2n - 1$ to its $2n$ numbers $h(x_k)$, $h'(x_k)$. If all these numbers are 0, then $h$ has $n$ double zeros, so $h = 0$. The map is injective between two spaces of the dimension $2n$, so it is surjective.

*The remainder.* Let $\pi_n = p_n/\kappa_n = (x - x_1) \cdots (x - x_n)$, and let $m$ and $M$ be the least and the greatest value of $f^{(2n)}$ on $[a, b]$. We show that
$$ \frac{m}{(2n)!} \, \pi_n(x)^2 \le f(x) - h(x) \le \frac{M}{(2n)!} \, \pi_n(x)^2 \qquad (a \le x \le b) . $$ {#eq:opol-hermite-remainder}
At a node all terms are 0. Let $x$ be a different point, and choose the number $c$ such that $F = f - h - c \, \pi_n^2$ vanishes at $x$. Then $F$ has $n + 1$ different zeros. By the theorem of Rolle (@thm:rolle) $F'$ has $n$ zeros between them. Also $F'(x_k) = 0$ at the $n$ nodes. So $F'$ has at least $2n$ different zeros in $[a, b]$. We use the theorem of Rolle $2n - 1$ more times: $F^{(2n)}$ has a zero $\eta \in [a, b]$. But $F^{(2n)} = f^{(2n)} - c \, (2n)!$. So $c = f^{(2n)}(\eta)/(2n)!$, and this number lies between $\frac{m}{(2n)!}$ and $\frac{M}{(2n)!}$.

*The integral.* The rule is exact for $h$, so $\int h \, d\mu = \sum w_k \, h(x_k) = \sum w_k \, f(x_k)$. Also $\int \pi_n^2 \, d\mu = \kappa_n^{-2}$. We integrate @eq:opol-hermite-remainder. The left side of @eq:opol-gauss-error, multiplied by $(2n)! \, \kappa_n^2$, lies between $m$ and $M$. By the intermediate value theorem (@thm:intermediate-value) it is a value of $f^{(2n)}$.
:::

::: example ex:opol-error-bound (The bound for five nodes)
For the Legendre weight $\kappa_n = \sqrt{n + \frac12} \; \frac{(2n)!}{2^n n!^2}$. For $n = 5$ this gives $\kappa_5^2 = 341.09$. All derivatives of $f(x) = e^x$ lie between $e^{-1}$ and $e$ on $[-1, 1]$. So the integral minus the rule lies between
$$ \frac{e^{-1}}{10! \; \kappa_5^2} = 2.97 \cdot 10^{-10} \qquad \text{and} \qquad \frac{e}{10! \; \kappa_5^2} = 2.20 \cdot 10^{-9} . $$
The true value is $8.25 \cdot 10^{-10}$. For $n = 3$ the same formula gives the bounds $2.34 \cdot 10^{-5}$ and $1.73 \cdot 10^{-4}$, and the true value is $6.55 \cdot 10^{-5}$.
:::

::: corollary cor:opol-gauss-convergence (Convergence) {lean="none: rests on thm:opol-gauss"}
Let the support of $\mu$ be contained in a bounded interval $[a, b]$, and let $f \colon [a, b] \to \mathbb{C}$ be continuous. Then the values of the Gauss rules with $n$ nodes converge to $\int f \, d\mu$ as $n \to \infty$.
:::

::: proof
It is enough to consider a real function $f$. Let $\varepsilon > 0$. By the theorem of Weierstrass (@thm:weierstrass-approximation) there is a polynomial $p$ with $|f - p| \le \varepsilon$ on $[a, b]$. Let $2n - 1 \ge \deg p$. Then the rule is exact for $p$. All nodes lie in $[a, b]$. The weights are positive with the sum $\mu(\mathbb{R})$, so
$$ \Big| \int f \, d\mu - \sum_{k=1}^n w_k f(x_k) \Big| \le \int |f - p| \, d\mu + \sum_{k=1}^n w_k \, |p(x_k) - f(x_k)| \le 2 \varepsilon \, \mu(\mathbb{R}) . $$
:::

The proof needs positive weights. Rules with $n$ equally spaced nodes and the weights $\int \ell_k \, dx$ have negative weights for large $n$, and they do not converge for all continuous functions. The bounded interval is important too. In @sec:opol-favard we shall see two different measures on $(0, \infty)$ that have the same Gauss rules. So these rules cannot converge to both integrals.

::: check chk:opol-quadrature
1. Why does the Gauss rule with $n$ nodes integrate $p_j \, p_k$ exactly for $j, k \le n - 1$?
2. Is a Gauss rule with $n + 1$ nodes better than the rule with $n$ nodes for each function $f$? Give a reason or an example.
3. Let $f^{(2n)} > 0$ on $[a, b]$. Is the value of the rule too small or too large?
:::
