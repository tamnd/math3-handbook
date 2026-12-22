---
title: Series of complex functions
---

A [[series]] of complex numbers $\sum_{n \ge 0} a_n$ converges when its partial sums $s_n = a_0 + \dots + a_n$ converge in $\mathbb{C}$. Since $|\operatorname{Re} w|, |\operatorname{Im} w| \le |w| \le |\operatorname{Re} w| + |\operatorname{Im} w|$, the series $\sum a_n$ converges exactly when $\sum \operatorname{Re} a_n$ and $\sum \operatorname{Im} a_n$ converge, and then
$$ \sum_{n=0}^\infty a_n = \sum_{n=0}^\infty \operatorname{Re} a_n + i \sum_{n=0}^\infty \operatorname{Im} a_n . $$
The terms of a convergent series tend to $0$, since $a_n = s_n - s_{n-1}$.

## Absolute convergence

The series $\sum a_n$ converges absolutely when $\sum |a_n|$ converges, as in N1 ([[absolute-convergence]]). The plane $\mathbb{C}$ is complete, so an absolutely convergent series converges, as in N3 (@thm:nsp-absolute-series).

Two theorems of N1 on absolutely convergent series carry over with the same proofs. A [[rearrangement]] of an absolutely convergent series converges absolutely to the same sum (@prop:ser-rearrange-absolute). The [[cauchy-product]] of two absolutely convergent series, the series $\sum c_n$ with $c_n = \sum_{k=0}^{n} a_k b_{n-k}$, converges absolutely to the product of their sums (@thm:cauchy-product).

## Uniform convergence on sets of the plane

Let $E$ be a set of complex numbers, and let $f_n \colon E \to \mathbb{C}$ be functions. The sequence $f_n$ converges uniformly on $E$ to $f$ when
$$ \sup_{z \in E} |f_n(z) - f(z)| \to 0 . $$
This is [[uniform-convergence-metric]] for maps into the metric space $\mathbb{C}$, as in N3, Chapter 7. A series $\sum f_n$ converges uniformly on $E$ when its partial sums do. A uniform limit of continuous functions is continuous (@thm:nsp-uniform-limit), so the sum of a uniformly convergent series of continuous functions is continuous.

N1 and N3 prove the next test for real functions (@thm:weierstrass-m-test, @prop:nsp-m-test). The proof for complex functions is the same.

::: proposition prop:cps-m-test (Weierstrass M-test)
Let $f_n \colon E \to \mathbb{C}$ be functions on a set $E \subseteq \mathbb{C}$, and let $M_n$ be numbers with $|f_n(z)| \le M_n$ for all $z \in E$ and $\sum M_n < \infty$. Then $\sum f_n$ converges absolutely at each point of $E$ and uniformly on $E$, and its sum $f$ satisfies
$$ \Big| f(z) - \sum_{k=0}^{n} f_k(z) \Big| \le \sum_{k=n+1}^{\infty} M_k \qquad \text{for all } z \in E . $$ {#eq:cps-m-test}
If each $f_n$ is continuous on $E$, then $f$ is continuous on $E$.
:::

::: proof
For each $z$ the series converges absolutely by comparison with $\sum M_n$. The tail of $\sum f_k(z)$ after $n$ terms has modulus at most $\sum_{k > n} M_k$, which gives @eq:cps-m-test. The right side does not depend on $z$ and tends to $0$, so the convergence is uniform. The last claim follows from @thm:nsp-uniform-limit.
:::

::: lean prop:cps-m-test
:::

The M-test asks for absolute bounds. It cannot see a series that converges uniformly only because its terms cancel, and @exr:cps-fejer gives such a series. For power series, however, the M-test is the main tool.

::: pitfall pit:cps-uniform-open
A series can converge at each point of an open set without converging uniformly on it, as the geometric series shows on $|z| < 1$: its remainder $z^{n+1}/(1 - z)$ is not bounded there. With $M_n = r^n$ the M-test gives uniform convergence on each closed disc $|z| \le r$ with $r < 1$. For continuity this does not matter. Each point of the open disc lies in such a closed disc, and continuity at a point depends only on the values near it.
:::

Convergence that is uniform on each compact subset of an open set is the right notion for the rest of the book. Each compact subset of the unit disc lies in a closed disc $|z| \le r$ with $r < 1$, so the geometric series converges in this sense on the unit disc.

::: check chk:cps-series
1. Does the series $\sum_{n \ge 0} \left( \frac{1 + i}{2} \right)^n$ converge? Find its sum.
2. Show that $\sum_{n \ge 1} \frac{z^n}{n^3 + |z|}$ converges uniformly on $|z| \le 1$.
3. On which closed discs $|z| \le r$ does the M-test give uniform convergence of $\sum_{n \ge 0} 2^n z^n$?
:::
