---
title: Bounded at each point
---

The difference quotients of the opening are bounded functionals on the polynomials, and they are bounded at each polynomial. Their norms are not bounded. The uniform boundedness principle of N3 shows that this can only happen on a space that is not complete.

::: proposition prop:omap-polynomials (Difference quotients on the polynomials)
Let $\mathcal{P}$ be the space of the real polynomials with the norm $\lVert p \rVert_\infty = \max_{[0, 1]} |p|$, and let $T_k p = k \big( p(1/k) - p(0) \big)$ for $k \ge 1$.

1. Each $T_k$ is a bounded functional on $\mathcal{P}$, with $k \le \lVert T_k \rVert \le 2k$.
2. For each $p \in \mathcal{P}$, $T_k p \to p'(0)$. So $\sup_k |T_k p| < \infty$.
3. The space $\mathcal{P}$ is not complete.
:::

::: proof
1. $|T_k p| \le k \big( |p(1/k)| + |p(0)| \big) \le 2k \lVert p \rVert_\infty$. For the lower bound, let $p_N(x) = (1 - x)^N$. Then $\lVert p_N \rVert_\infty = 1$ and $|T_k p_N| = k \big( 1 - (1 - 1/k)^N \big)$, which tends to $k$ as $N \to \infty$.
2. By the mean value theorem, $T_k p = p'(\xi_k)$ for some $\xi_k$ between $0$ and $1/k$, and $p'$ is continuous at $0$.
3. If $\mathcal{P}$ were complete, part 2 and @thm:baire-uniform-boundedness would give $\sup_k \lVert T_k \rVert < \infty$. This is false by part 1.
:::

::: lean prop:omap-polynomials
:::

The same formula defines bounded functionals $T_k$ on $C[0, 1]$, with the same bounds on the norms, and $C[0, 1]$ is complete. So the family cannot be bounded at each point of $C[0, 1]$. By part 2 of @thm:baire-uniform-boundedness, the functions $f$ with $\sup_k |T_k f| = \infty$ form a residual set, and in particular a dense set. The function $\sqrt{x}$ is one of them, since $T_k \sqrt{x} = k \cdot k^{-1/2} = \sqrt{k}$. Each continuous function is a uniform limit of functions with unbounded secant slopes at $0$.

The theorem of Baire also shows directly that $\mathcal{P}$ is not complete. Let $\mathcal{P}_n$ be the polynomials of degree at most $n$. Each $\mathcal{P}_n$ has finite dimension, so it is complete, and so it is closed in $\mathcal{P}$. No $\mathcal{P}_n$ contains a ball of $\mathcal{P}$. Indeed, if $\mathcal{P}_n$ contains the ball with center $p$ and radius $r$, then it contains $p + \frac{r}{2} x^{n+1}$, since $\lVert x^{n+1} \rVert_\infty = 1$. Then it contains $x^{n+1}$, which is false. So $\mathcal{P} = \bigcup_n \mathcal{P}_n$ is a countable union of closed sets with empty interior. By part 3 of @cor:baire-category, a complete space is never such a union.

## The principle and its proof

N3 proved the principle for a family of bounded operators $T_i \colon X \to Y$, where $X$ is a Banach space and $Y$ is a normed space (@thm:baire-uniform-boundedness). If $\sup_i \lVert T_i x \rVert < \infty$ for each $x$, then $\sup_i \lVert T_i \rVert < \infty$. The proof has two steps. First, the closed sets $A_n = \{ x : \lVert T_i x \rVert \le n \text{ for all } i \}$ cover $X$, so by the theorem of Baire one of them contains a ball. Second, linearity moves this ball to the origin, and a bound on a ball is a bound on the norms. In detail, let $A_n$ contain the ball with center $x_0$ and radius $r$. For $\lVert x \rVert < r$ and each $i$,
$$ \lVert T_i x \rVert \le \lVert T_i (x_0 + x) \rVert + \lVert T_i x_0 \rVert \le 2 n , $$
so $\lVert T_i \rVert \le 2 n / r$ for each $i$. For the family $T_k$ on $\mathcal{P}$, part 1 of @prop:omap-polynomials shows that no set $A_n$ contains a ball. @cor:baire-pointwise-limit adds that a limit at each point of bounded operators on a Banach space is a bounded operator. The space $c_{00}$ of @ex:baire-c00 and the space $\mathcal{P}$ above show that completeness is necessary.

All the theorems of this chapter have the same form. A complete space is a countable union of closed sets, Baire gives a ball inside one of them, and linearity spreads the ball over the whole space. Section 5.2 applies the principle to sequences of operators, with quadrature rules and Fourier series as examples. Sections 5.3 and 5.4 prove the open mapping theorem and the bounded inverse theorem, and Section 5.5 proves the closed graph theorem. Section 5.6 uses it for complemented subspaces, and Section 5.7 returns to the inverse function theorem of N3.

::: check chk:omap-examples
1. Let $\delta_k f = f(1/k)$ on $C[0, 1]$. Find $\lVert \delta_k \rVert$. Is the family bounded at each point?
2. Let $f(x) = x \sin(1/x)$ for $x > 0$ and $f(0) = 0$. Compute $T_k f$. Is the sequence bounded? Does it converge?
3. Why does the proof of part 3 of @prop:omap-polynomials fail for $C[0, 1]$?
:::
