---
title: Exercises
---

::: exercise exr:expo-triangles {level=1}
Let $T$ be the number of triangles of $G(n, p)$, with $n \ge 3$. Find the least $c$ such that a change of one pair changes $T$ by at most $c$. Find the least $c'$ such that a change of the pairs at one vertex changes $T$ by at most $c'$. Which of the two windows that @thm:expo-bounded-differences gives for $T$ is smaller?
:::

::: exercise exr:expo-independence-lipschitz {level=1}
Show that the independence number $\alpha$ is edge Lipschitz. Find a graph and a pair whose change changes $\alpha$ by exactly 1. Do the same for the chromatic number.
:::

::: exercise exr:expo-azuma-hundred {level=1}
A martingale $(X_i)_{0 \le i \le 100}$ has $|X_i - X_{i-1}| \le 1$ for each $i$. Use part 1 of P3, @prop:mart-azuma to find the least $s$ for which it gives $\mathbb{P}(X_{100} - X_0 \ge s) \le 0.01$. Do the same with @thm:expo-bounded-differences when $X_{100} - X_0$ is the centered sum of 100 independent variables with values in $\{0, 1\}$.
:::

::: exercise exr:expo-clique-three {level=1}
Let $X_0, X_1, X_2, X_3$ be the edge exposure martingale of the clique number of $G(3, 1/2)$. Find $X_0$ and the two values of $X_1$, and check that their mean is $X_0$.
:::

::: exercise exr:expo-which-lipschitz {level=1}
Take four functions of a graph on $[n]$: the number of edges, the number of isolated vertices, the maximum degree, and the number of components. For each, find the least $c$ such that a change of one pair changes it by at most $c$.
:::

::: exercise exr:expo-vertex-edges {level=2}
Let $e(H)$ be the number of edges of $H$. Find the vertex exposure martingale $(Y_i)$ of $e(G(n, p))$ in closed form, and show that $|Y_i - Y_{i-1}| \le i - 1$. What does @thm:expo-bounded-differences give with these steps?
:::

::: exercise exr:expo-from-azuma {level=2}
Let $f$ and $c_k$ be as in @thm:expo-bounded-differences. Use part 1 of P3, @prop:mart-azuma with the martingale $(M_k)$ of the proof to get a bound for $\mathbb{P}(Z - \mathbb{E}Z \ge t)$. Compare it with @eq:expo-bounded-differences at $t = \lambda \sqrt{C}$.
:::

::: exercise exr:expo-clique-windows {level=2}
Use @thm:expo-bounded-differences to find windows for the clique number of $G(n, 1/2)$, once with edge exposure and once with vertex exposure. Compare both with @thm:smm-clique-two-point.
:::

::: exercise exr:expo-distinct-values {level=2}
Let $\xi_1, \dots, \xi_N$ be independent and uniform on $[K]$, and let $X$ be the number of distinct values among them. Show that $X$ is certifiable and that a change of one $\xi_i$ changes $X$ by at most 1. What does @cor:expo-median give for $X$?
:::

::: exercise exr:expo-lis-compute {level=2 compute=true}
Sample $L_n$ 400 times for $n = 10^3$, $10^4$ and $10^5$, with the length of @alg:expo-patience. Print the mean, the median and the sample standard deviation, and divide the standard deviation by $n^{1/4}$ and by $n^{1/6}$. Which scale fits the samples?
:::

::: exercise exr:expo-lean-azuma {level=2 lean=true}
In Lean with Mathlib, prove the inequality of Azuma and Hoeffding with the same parameter $c$ at each step. Show that if $Y_0$ and each later step, given the past, have a sub-Gaussian moment generating function with parameter $c$, then $\mathbb{P}(\sum_{i < n} Y_i \ge s) \le \exp(-s^2/(2nc))$ for $s \ge 0$. Use `ProbabilityTheory.measure_sum_ge_le_of_hasCondSubgaussianMGF`.
:::

::: exercise exr:expo-cube-half {level=2}
Let $n$ be even and let $A \subseteq \{0, 1\}^n$ be the set of points with at most $n/2$ ones. Show that $A$ has at least $2^{n-1}$ points and that $d_H(x, A) = \max(0, |x| - n/2)$, where $|x|$ is the number of ones. Use Hoeffding's inequality (P1, @thm:hoeffding) to find a radius $r$ with $\mathbb{P}(d_H(\xi, A) \ge r) \le \varepsilon$, and compare it with the radius of @thm:expo-cube.
:::

::: exercise exr:expo-five-values {level=3}
Let $k \ge 3$ and $\alpha > 1/2 + 1/k$, let $c > 0$, and let $p = n^{-\alpha}$. Prove that whp every set of at most $c\sqrt{n}$ vertices of $G(n, p)$ spans a $k$-colorable graph. Deduce that for $\alpha > 3/4$ the chromatic number of $G(n, p)$ takes one of five consecutive values whp.
:::

::: exercise exr:expo-talagrand-hamming {level=3}
Show that $d_T(x, A) \ge d_H(x, A)/\sqrt{N}$. Deduce a bound of the form of @thm:expo-cube from @thm:expo-talagrand, and compare the two radii.
:::

::: exercise exr:expo-lcs-talagrand {level=3}
Let $r \ge 1$, and change @def:expo-certifiable so that the set $I$ has $|I| \le rs$. Prove that @thm:expo-certifiable then holds with $t\sqrt{rb}$ in place of $t\sqrt{b}$. Apply this with $r = 2$ to the length of a longest common subsequence of two independent uniform words of length $n$ over a finite alphabet, and compare with P3, @exr:mart-azuma-lcs.
:::

::: exercise exr:expo-matching {level=3}
Let $\nu$ be the largest number of disjoint edges in $G(n, p)$. Show that $\nu$, as a function of the pair indicators, is certifiable and edge Lipschitz. For $p = n^{-3/2}$, compare the window of @cor:expo-median with the window of @cor:expo-graph-lipschitz.
:::

::: exercise exr:expo-bounded-values {level=4 source=shamirspencer1987}
Read the paper of Shamir and Spencer. Find the bound on the number of values of $\chi(G(n, n^{-\alpha}))$ for $1/2 < \alpha \le 5/6$, and explain which step of the proof of @thm:expo-shamir-spencer changes.
:::

::: exercise exr:expo-talagrand-general {level=4 source=talagrand1995}
Read the paper of Talagrand. Find the form of @thm:expo-talagrand there for a general product of probability spaces, and compare its proof with the proof of this chapter.
:::
