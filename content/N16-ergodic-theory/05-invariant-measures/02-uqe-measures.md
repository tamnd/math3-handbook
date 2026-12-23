---
title: The set of invariant measures
---

Let $M(X, T)$ be the set of the Borel probability measures $\mu$ on $X$ that $T$ keeps, so $T_*\mu = \mu$. They are the invariant integrals of N10.

::: proposition prop:uqe-integrals (Measures and integrals)
Let $X$ be a compact metric space and $T : X \to X$ continuous. For $\mu \in M(X, T)$ let $J_\mu(f) = \int f \, d\mu$ for $f \in C(X)$. The map $\mu \mapsto J_\mu$ is a bijection from $M(X, T)$ to the set of the [[invariant-integral|invariant integrals]] of $T$. So $T$ is uniquely ergodic exactly if $M(X, T)$ has one element.
:::

::: proof
Each $J_\mu$ is an invariant integral. Conversely, let $J$ be an invariant integral. By @thm:rmk-riesz there is exactly one Radon measure $\mu$ with $J = J_\mu$, and $\mu(X) = J(1) = 1$. Each Borel probability on $X$ is a Radon measure (@thm:rmk-regular). By @prop:mps-integral it is enough to test continuous functions, so $T$ keeps $\mu$.
:::

A sequence of probability measures [[weak-convergence-of-measures|converges weakly]] to $\mu$ if the integrals of each $f \in C(X)$ converge to $\int f \, d\mu$. This is the weak-star topology on the functionals $J_\mu$, and there it is given by a metric (@prop:wtop-sequential).

::: proposition prop:uqe-set (Shape of the set)
Let $X$ be a compact metric space and $T : X \to X$ continuous. The set $M(X, T)$ is nonempty and convex, and it is compact for weak convergence.
:::

::: proof
It is nonempty by @prop:wtop-invariant-measure, and it is convex since $T_*$ is linear. Let $\mu_n \in M(X, T)$. The functionals $J_{\mu_n}$ have the norm $1$, so a subsequence converges weak-star to a functional $J$ (@prop:wtop-sequential). It is positive with $J(1) = 1$, and $J(f \circ T) = J(f)$ holds in the limit. So $J$ is an invariant integral, and its measure lies in $M(X, T)$ by @prop:uqe-integrals.
:::

::: example ex:uqe-square (A map of an interval)
Let $Tx = x^2$ on $[0, 1]$. We claim $M(X, T) = \{ (1 - s) \delta_0 + s \delta_1 : 0 \le s \le 1 \}$. $T$ keeps these measures, since $0$ and $1$ are fixed. Let $\mu \in M(X, T)$ and $f \in C[0, 1]$. For $x < 1$ we have $T^n x = x^{2^n} \to 0$. By [[dominated-convergence-theorem|dominated convergence]] $\int f \, d\mu = \int f \circ T^n \, d\mu$ tends to $f(0) \, \mu([0, 1)) + f(1) \, \mu(\{1\})$. So $\mu = (1 - s)\delta_0 + s\delta_1$ with $s = \mu(\{1\})$. Only the two ends of this segment are ergodic.
:::

@fig:uqe-simplex shows a triangle instead of a segment.

::: figure fig:uqe-simplex {fig=n16-uqe-simplex width=0.95}
A map with two fixed points $a, b$ and one cycle $\{c, d\}$. Left: the map. Right: its invariant measures form a triangle with the corners $\delta_a$, $\delta_b$ and $\frac12(\delta_c + \delta_d)$. The bars at a point show its weights on $a$, $b$ and the cycle.
:::

A corner of a convex set is an [[extreme-point-convex|extreme point]]: it is not $s\nu_1 + (1 - s)\nu_2$ with $0 < s < 1$ and two different points $\nu_1, \nu_2$ of the set. And $\nu \ll \mu$ means that each null set of $\mu$ is one of $\nu$.

::: lemma lem:uqe-continuous (Nothing lies below an ergodic measure)
Let $\mu, \nu$ be probability measures on a measurable space, both kept by a measurable map $T$. If $\mu$ is ergodic and $\nu \ll \mu$, then $\nu = \mu$.
:::

::: proof
Let $B$ be measurable. By @thm:bkh-birkhoff $A_N 1_B \to \mu(B)$ almost everywhere for $\mu$, so also for $\nu$. The integral of $A_N 1_B$ for $\nu$ is $\nu(B)$, since $T$ keeps $\nu$. By dominated convergence $\nu(B) = \mu(B)$.
:::

::: theorem thm:uqe-extreme (Extreme points are the ergodic measures)
Let $X$ be a compact metric space and $T : X \to X$ continuous, invertible or not.

1. A measure $\mu \in M(X, T)$ is ergodic exactly if it is an extreme point of $M(X, T)$.
2. Two different ergodic measures $\mu, \nu \in M(X, T)$ are [[mutually-singular-measures|mutually singular]].
:::

::: proof
1. Suppose that $\mu$ is not ergodic. Then there is a Borel set $A$ with $T^{-1}A = A$ and $0 < \mu(A) < 1$. Let $s = \mu(A)$. Let $\nu_1(B) = \frac1s \mu(A \cap B)$ and $\nu_2(B) = \frac{1}{1 - s} \mu(B \setminus A)$. Since $A \cap T^{-1}B = T^{-1}(A \cap B)$, the map $T$ keeps $\nu_1$, and in the same way it keeps $\nu_2$. They are different on $A$, and $\mu = s\nu_1 + (1 - s)\nu_2$, so $\mu$ is not extreme.
Now let $\mu$ be ergodic, and let $\mu = s\nu_1 + (1 - s)\nu_2$ with $0 < s < 1$ and $\nu_1, \nu_2 \in M(X, T)$. Then $\nu_1 \ll \mu$ and $\nu_2 \ll \mu$, and $\nu_1 = \mu = \nu_2$ by @lem:uqe-continuous. Hence $\mu$ is extreme.
2. There is a Borel set $B$ with $\mu(B) \ne \nu(B)$. Let $E$ be the Borel set of the points $x$ with $A_N 1_B(x) \to \mu(B)$. By @thm:bkh-birkhoff $\mu(E) = 1$. For almost every $x$ with respect to $\nu$ the limit is $\nu(B)$, so $\nu(E) = 0$.
:::

::: corollary cor:uqe-one-ergodic (One ergodic measure is enough)
Let $X$ be a compact metric space and $T : X \to X$ continuous. Then $T$ has an ergodic measure in $M(X, T)$. If it has only one, then $M(X, T)$ has only one element.
:::

::: proof
By @prop:uqe-set the functionals $J_\mu$ with $\mu \in M(X, T)$ form a nonempty convex set in $C(X)^*$ that is compact for the weak-star topology. By the theorem of Krein and Milman (@thm:wtop-krein-milman) it is the closure of the convex hull of its extreme points. By @thm:uqe-extreme these are the ergodic measures. If there is only one, its hull is one point.
:::

So a uniquely ergodic map is ergodic for its one measure, and this explains the name.

::: check chk:uqe-measures
1. Find $M(X, T)$ for $Tx = \frac x2$ on $[0, 1]$, and for the identity of a set with three points.
2. Let $\mu, \nu$ be two different ergodic measures of $T$. Is $\frac12(\mu + \nu)$ ergodic? Name an invariant set that decides it.
3. The doubling map keeps $m$ and $\delta_0$. Give a set $E$ with $m(E) = 1$ and $\delta_0(E) = 0$, as in part 2 of @thm:uqe-extreme.
:::
