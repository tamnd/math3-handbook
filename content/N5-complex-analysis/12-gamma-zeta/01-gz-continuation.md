---
title: Analytic continuation
---

A holomorphic function is often given by a formula that has a meaning only on part of the plane, such as a power series or an integral. This section describes how such a function is extended step by step, and why each step has at most one result.

## Function elements

::: definition def:gz-function-element (Function element)
A **function element** is a pair $(f, D)$, where $D$ is an open disc and $f$ is holomorphic on $D$. A function element $(g, E)$ is a **direct analytic continuation** of $(f, D)$ if $D \cap E \ne \emptyset$ and $f = g$ on $D \cap E$.
:::

::: lean def:gz-function-element
:::

The intersection of two discs is convex, so it is connected. By the [[identity-theorem]] (@thm:cif-identity), the disc $E$ and the values of $f$ on a small disc in $D \cap E$ decide $g$. So for a given $E$ there is at most one direct continuation. The relation is symmetric, but it is not transitive: $(g, E)$ can continue $(f, D)$ and $(h, F)$ can continue $(g, E)$, while $f \ne h$ on $D \cap F$. In @ex:gz-log-chain a chain of direct continuations of the logarithm returns to its first disc with new values.

::: example ex:gz-geometric (The geometric series)
The series $f(z) = \sum_{n \ge 0} z^n$ has the disc of convergence $D(0, 1)$ and the sum $\frac{1}{1 - z}$. At $b = -\frac12$ the expansion of $\frac{1}{1 - z}$ is
$$ \frac{1}{1 - z} = \frac{1}{\frac32 - (z + \frac12)} = \sum_{n \ge 0} \Big( \frac23 \Big)^{n+1} \Big( z + \frac12 \Big)^n , $$
with the radius $\frac32$. So $(g, D(-\frac12, \frac32))$, with $g$ this new series, is a direct continuation of $(f, D(0, 1))$, and the new disc reaches to $-2$. By @thm:cps-recentering the series of $f$ recentred at $b$ always converges on $D(b, 1 - |b|)$. Its radius is the distance from $b$ to the nearest singular point, which here is $1$, so it can be larger than $1 - |b|$.
:::

A chain of such steps extends $f$ to a larger set. Each step uses the series of the last element at a new centre, and its disc of convergence goes as far as the nearest point where the function cannot be holomorphic.

## Continuation along a path

::: definition def:gz-continuation-path (Continuation along a path)
Let $\gamma \colon [0, 1] \to \mathbb{C}$ be a [[path]]. An **analytic continuation along a path** $\gamma$ is a finite sequence of function elements $(f_0, D_0), \dots, (f_n, D_n)$ with points $0 = s_0 < s_1 < \dots < s_n = 1$ such that

1. $\gamma([s_j, s_{j+1}]) \subseteq D_j$ for $j < n$, and $\gamma(1) \in D_n$;
2. $(f_{j+1}, D_{j+1})$ is a direct continuation of $(f_j, D_j)$ for $j < n$.

We say that $(f_n, D_n)$ is obtained from $(f_0, D_0)$ by continuation along $\gamma$.
:::

::: lean def:gz-continuation-path
:::

The point $\gamma(s_{j+1})$ lies in $D_j$ and in $D_{j+1}$, so the two discs meet. @fig:gz-chain shows a chain. Here each element is a power series, and each disc lies inside the disc of convergence of the series at its centre.

::: figure fig:gz-chain {fig=n5-gz-chain width=0.55}
A chain of discs $D_0, \dots, D_5$ along the path $\gamma(s) = 4s + 1.2 i \sin(\pi s)$ from $z_0 = 0$ to $z_5 = 4$, with the centres $z_j = \gamma(j/5)$. The crosses are singular points of the function. Each disc has $0.9$ times the radius that reaches the nearest cross, each piece of the path from $z_j$ to $z_{j+1}$ lies in $D_j$, and each centre $z_{j+1}$ lies in $D_j$.
:::

## Uniqueness

Two chains along the same path can use different discs and different points $s_j$. The next theorem says that the end result does not depend on these choices.

::: theorem thm:gz-uniqueness (Uniqueness of continuation along a path) {lean="none: needs a common subdivision of two continuations along a path; the proof is long"}
Let $(f_0, D_0), \dots, (f_n, D_n)$ with the points $s_j$, and $(g_0, E_0), \dots, (g_m, E_m)$ with the points $t_k$, be two continuations along the same path $\gamma$. If $f_0 = g_0$ near $\gamma(0)$, then $f_n = g_m$ on $D_n \cap E_m$.
:::

::: proof
Let $I_j = [s_j, s_{j+1}]$ for $j < n$ and $I_n = \{1\}$, and define $J_k$ in the same way from the points $t_k$. We prove by induction on $j + k$ the claim: if $I_j \cap J_k \ne \emptyset$, then $f_j = g_k$ on $D_j \cap E_k$. This set is convex and contains a point of the path, so it is a region. By the identity theorem it is enough to prove $f_j = g_k$ on a small disc in it.

For $j + k = 0$ this is the hypothesis. Let $j + k > 0$ with $I_j \cap J_k \ne \emptyset$, and assume $s_j \ge t_k$; the other case is the same with the roles exchanged. Then $j \ge 1$ and $s_j \in J_k$, so the interval $I_{j-1}$, which ends at $s_j$, meets $J_k$. By the induction hypothesis $f_{j-1} = g_k$ on $D_{j-1} \cap E_k$. The point $p = \gamma(s_j)$ lies in $D_{j-1}$, $D_j$ and $E_k$. On a small disc about $p$ in all three sets, $f_j = f_{j-1} = g_k$. So $f_j = g_k$ on $D_j \cap E_k$.

At the end $I_n = J_m = \{1\}$, and the claim gives $f_n = g_m$ on $D_n \cap E_m$.
:::

So the terminal element is determined near $\gamma(1)$ by the initial element and the path. In Mathlib the identity theorem used here is `AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq`.

::: example ex:gz-log-chain (The logarithm along the circle)
Let $D_j = D(e^{2\pi i j/8}, 1)$ for $j = 0, \dots, 8$, and let $f_0$ be the principal logarithm on $D_0$ (@def:cps-principal-log). No $D_j$ contains $0$, so on each $D_j$ there is a branch of $\log z$. Choose $f_{j+1}$ as the branch equal to $f_j$ on $D_j \cap D_{j+1}$. With $\gamma(s) = e^{2\pi i s}$ and $s_j = j/8$, this is a continuation along $\gamma$, since each arc of angle $\frac{\pi}{4}$ stays at a distance at most $2 \sin \frac{\pi}{8} < 1$ from its first point. Each step adds $\frac{\pi i}{4}$ to the value at the centre, so $f_8(1) = 2\pi i$. The discs $D_0$ and $D_8$ are equal, but $f_8 = f_0 + 2\pi i$. So a continuation around a closed path can return with new values.
:::

::: check chk:gz-continuation
1. Find the radius of the series of $\frac{1}{1 - z}$ about $b = \frac{i}{2}$.
2. Is $(\operatorname{Log}(z), D(-1 + i, 1))$ a direct continuation of $(\operatorname{Log}(z), D(-1 - i, 1))$? Explain.
3. Let $f(z) = \sum_{n \ge 1} \frac{z^n}{n}$ on $D(0, 1)$. Which function of $z$ is $f$, and at which point does every continuation of $f$ stop?
:::
