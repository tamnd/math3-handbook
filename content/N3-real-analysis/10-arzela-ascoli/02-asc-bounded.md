---
title: Pointwise and uniform bounds
---

From now on, $K$ is a compact metric space and $C(K)$ is the Banach space of the continuous real functions on $K$, with the max norm $\lVert f \rVert_\infty = \max_{x \in K} |f(x)|$ (@thm:nsp-ck-banach). A bounded set of $C(K)$ is a family with one bound for all the values of all its functions. A weaker condition asks for a bound at each point.

::: definition def:asc-pointwise-bounded (Pointwise bounded family)
A family $\mathcal{F}$ of real functions on a set $X$ is **pointwise bounded** when $\sup_{f \in \mathcal{F}} |f(x)| < \infty$ for each $x \in X$. It is **uniformly bounded** when $\sup_{f \in \mathcal{F}} \sup_{x \in X} |f(x)| < \infty$.
:::

::: lean def:asc-pointwise-bounded
:::

A subset of $C(K)$ is uniformly bounded exactly when it is a bounded set of the normed space $C(K)$. A uniformly bounded family is pointwise bounded. The converse fails, even on $[0, 1]$.

::: example ex:asc-pointwise-not-uniform (Pointwise bounds without a uniform bound)
For $n \ge 1$ let $f_n$ be the tent function on $[0, 1]$ that is $0$ outside $(\tfrac1{2n}, \tfrac1n)$ and takes the value $n$ at the midpoint $\tfrac{3}{4n}$. At $x = 0$ all the values are $0$. At $x > 0$, only the $n$ with $\tfrac{1}{2n} < x$ and $x < \tfrac1n$ give a value other than $0$, and there are at most finitely many such $n$. So the family is pointwise bounded. But $\lVert f_n \rVert_\infty = n$, so it is not uniformly bounded. It is not equicontinuous at $0$: for each $\delta > 0$ and each $n > 1/\delta$, the point $\tfrac{3}{4n}$ lies within $\delta$ of $0$, and $f_n$ changes by $n \ge 1$ between the two points.
:::

The tents grow steeper as they grow higher. On a compact space, equicontinuity forbids this, and the pointwise bounds become one bound.

::: proposition prop:asc-uniform-bound (Equicontinuous families are bounded)
Let $\mathcal{F} \subseteq C(K)$ be equicontinuous and pointwise bounded. Then $\mathcal{F}$ is uniformly bounded.
:::

::: proof
By @thm:asc-uniform-equicontinuity the family is uniformly equicontinuous. Take $\delta$ for $\varepsilon = 1$ in @eq:asc-uniformly-equicontinuous. The compact space $K$ is totally bounded, so it has a finite $\delta$-net $x_1, \dots, x_m$ (@def:cpt-epsilon-net). Let $M_i = \sup_{f \in \mathcal{F}} |f(x_i)|$, which is finite since the family is pointwise bounded. For $x \in K$ choose $i$ with $d(x, x_i) < \delta$. Then for each $f \in \mathcal{F}$,
$$ |f(x)| \le |f(x_i)| + |f(x) - f(x_i)| < \max(M_1, \dots, M_m) + 1 . $$
:::

::: lean prop:asc-uniform-bound
:::

The proof uses finitely many points at which the values are known, and equicontinuity carries the bound from them to all of $K$. The theorem of Arzelà and Ascoli in @sec:asc-theorem uses the same idea for convergence in place of bounds.

Both hypotheses on $K$ and on $\mathcal{F}$ matter. The functions $f_n(x) = \min(x, n)$ on $[0, \infty)$ have slopes at most $1$, so they form a uniformly equicontinuous family. At each $x$ they are bounded by $x$. But $\sup_x f_n(x) = n$, so no single number bounds all of them. Here the space $[0, \infty)$ is not compact.

## Osgood's theorem again

@prop:baire-osgood gave a bound on some ball for any family of continuous functions on a complete space that is bounded at each point. It came from the Baire category theorem, and it gives no control off that ball. @prop:asc-uniform-bound gives the bound on all of $K$, and its proof is shorter, but it asks for equicontinuity. The two results answer different questions. The theorem of Baire works for any family, and equicontinuity is a strong hypothesis that holds for special families, such as the solutions of a differential equation.

## Closures of equicontinuous families

The theorem of the next section speaks of closed sets of $C(K)$. A limit of functions of an equicontinuous family keeps the same $\delta$.

::: lemma lem:asc-closure (The closure keeps equicontinuity)
Let $\mathcal{F}$ be a family of real functions on a metric space $X$, and let $\overline{\mathcal{F}}$ be the set of the functions $g \colon X \to \mathbb{R}$ that are pointwise limits of sequences in $\mathcal{F}$. If $\mathcal{F}$ is equicontinuous at $x_0$, or uniformly equicontinuous, then so is $\overline{\mathcal{F}}$, with the same $\delta$ for each $\varepsilon$. If $\mathcal{F}$ is pointwise bounded, then so is $\overline{\mathcal{F}}$. In particular, the closure in $C(K)$ of an equicontinuous and pointwise bounded set is equicontinuous and pointwise bounded.
:::

::: proof
Let $g = \lim f_n$ pointwise with $f_n \in \mathcal{F}$. Let $\varepsilon > 0$, and let $\delta$ serve $\varepsilon/2$ at $x_0$ for the family $\mathcal{F}$. If $d(x, x_0) < \delta$, then $|f_n(x) - f_n(x_0)| < \varepsilon/2$ for all $n$, and in the limit $|g(x) - g(x_0)| \le \varepsilon/2 < \varepsilon$. The same argument works for the uniform condition. The bound $|f_n(x)| \le \sup_{f \in \mathcal{F}} |f(x)|$ passes to the limit as well. Uniform convergence implies pointwise convergence, so the closure in $C(K)$ lies in $\overline{\mathcal{F}}$.
:::

::: check chk:asc-bounded
1. Is the family $\{ f_n(x) = \sin(nx) \}$ on $[0, \pi]$ pointwise bounded? Uniformly bounded?
2. Is the family $\{ f_n(x) = n x \}$ on $[0, 1]$ pointwise bounded? Is it equicontinuous at $0$?
3. In the proof of @prop:asc-uniform-bound, why may we not use the pointwise bound at each point of $K$ directly?
:::
