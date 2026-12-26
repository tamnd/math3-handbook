---
title: Exercises
---

::: exercise exr:bsp-harmonic {level=1}
Let $x = (1, \frac12, \frac13, \ldots)$. Find $\lVert x \rVert_2$ and $\lVert x \rVert_\infty$. Explain why $x \notin \ell^1$. For which $p$ is $x \in \ell^p$?
:::

::: exercise exr:bsp-pnorm-limit {level=1}
Use the bounds $1 \le s \le n$ of @alg:bsp-pnorm to show that $\lVert x \rVert_\infty \le \lVert x \rVert_p \le n^{1/p} \lVert x \rVert_\infty$ for $x \in \mathbb{R}^n$. Deduce that $\lVert x \rVert_p \to \lVert x \rVert_\infty$ as $p \to \infty$. Find $\lVert (3, 4) \rVert_p$ for $p = 1, 2, 4$.
:::

::: exercise exr:bsp-faber-parabola {level=1}
Find the Faber-Schauder coefficients of $f(x) = x (1 - x)$ at the levels $0$ and $1$, and the values $f(0)$ and $f(1) - f(0)$. Guess the coefficients at level $j$.
:::

::: exercise exr:bsp-quotient-axis {level=1}
In the plane with the max norm, let $M$ be the first axis. Find the quotient norm of the class of $(1, 2)$. Do the same with the norm $\lVert \cdot \rVert_1$.
:::

::: exercise exr:bsp-l1-dense-l2 {level=2}
Show that $\ell^1$ is a dense subspace of $\ell^2$ that is not closed. Deduce that $\lVert \cdot \rVert_1$ and $\lVert \cdot \rVert_2$ are not equivalent norms on $\ell^1$. Give sequences $x$ with $\lVert x \rVert_1 / \lVert x \rVert_2$ as large as you wish.
:::

::: exercise exr:bsp-c1-norm {level=2}
On $C^1[0, 1]$ let $N(f) = |f(0)| + \lVert f' \rVert_\infty$.

1. Show that $N$ is a norm, equivalent to the norm $\lVert \cdot \rVert_{C^1}$ of @prop:nsp-derivative-limit.
2. Give $\mathbb{R} \times C[0, 1]$ the norm $|a| + \lVert g \rVert_\infty$. Show that $f \mapsto (f(0), f')$ is an isometric isomorphism of $C^1[0, 1]$ with the norm $N$ onto this space. Deduce again that $C^1[0, 1]$ is complete.
:::

::: exercise exr:bsp-basis-c {level=2}
Show that $\mathbf{1} = (1, 1, \ldots)$ followed by $e_1, e_2, \ldots$ is a Schauder basis of $c$. Find the coefficients of $x \in c$.
:::

::: exercise exr:bsp-c-c0-norms {level=2}
Let $T \colon c \to c_0$ be the isomorphism in the proof of @prop:bsp-c-c0.

1. For $a > 0$ let $T_a x = (a L, x_1 - L, x_2 - L, \ldots)$, with $L = \lim x_n$, so $T_1 = T$. Show that $T_a$ is an isomorphism of $c$ onto $c_0$ with $\lVert T_a \rVert = \max(a, 2)$ and $\lVert T_a^{-1} \rVert = 1 + 1/a$.
2. Show that $\lVert T_a \rVert \, \lVert T_a^{-1} \rVert \ge 3$, with equality for $a = 2$. Deduce that $d(c, c_0) \le 3$.
3. Let $S$ be any isomorphism of $c$ onto $c_0$. Show that $\lVert S \rVert \, \lVert S^{-1} \rVert > 1$.
:::

::: exercise exr:bsp-dist-c0 {level=2}
Show that the distance in $\ell^\infty$ from $x$ to $c_0$ is $\limsup_n |x_n|$. So this is the quotient norm of $[x]$ in $\ell^\infty / c_0$.
:::

::: exercise exr:bsp-quotient-open {level=2}
Let $M$ be a closed subspace of a normed space $X$. Show that the quotient map $\pi$ maps the open unit ball of $X$ onto the open unit ball of $X/M$. Deduce that $\pi$ maps open sets to open sets.
:::

::: exercise exr:bsp-completion-proof {level=3}
Prove @thm:bsp-completion.

1. On the classes of Cauchy sequences of $X$, show that the sums, the multiples and the norm $\lim \lVert x_n \rVert$ do not depend on the choice in a class.
2. Show that $\widehat{X}$ is a normed space, complete by @thm:cmpl-completion-exists, and that $\iota x$, the class of the constant sequence, keeps the norm.
3. Show that the map $\varphi$ of @thm:cmpl-completion-exists is linear.
:::

::: exercise exr:bsp-quotient-proof {level=3}
Prove @thm:bsp-quotient-banach. Fill in the steps after the statement: the choice of the $x_k$, the convergence of $\sum x_k$, and the limit $\sum \xi_k = \pi x$.
:::

::: exercise exr:bsp-faber-rates {level=3}
Let $f \in C[0, 1]$ and let $a_{j,k}$ be its Faber-Schauder coefficients.

1. If $|f(s) - f(t)| \le L |s - t|$ for all $s, t$, show that $|a_{j,k}| \le L 2^{-j-1}$ and $\lVert f - L_n f \rVert_\infty \le L 2^{-n-1}$.
2. If $f$ has a continuous second derivative, show that $\lVert f - L_n f \rVert_\infty \le \lVert f'' \rVert_\infty 4^{-n} / 8$, with equality for $f(x) = x^2$.
:::

::: exercise exr:bsp-l1-nearest {level=3}
In the plane with $\lVert \cdot \rVert_1$, find all the points of the line through $(1, 1)$ nearest to $(1, 0)$. Explain why there are many, and why @thm:bsp-nearest-point does not apply. Find the nearest points with $\lVert \cdot \rVert_2$ and $\lVert \cdot \rVert_\infty$.
:::

::: exercise exr:bsp-banach-1922 {level=4 source=banach1922}
Banach's thesis [@banach1922] takes as axioms the rules of a real vector space, a norm, and completeness. It then studies operations that are additive and continuous. Let $X$ and $Y$ be normed spaces and $F \colon X \to Y$ with $F(x + y) = F(x) + F(y)$ for all $x, y$.

1. Show that $F(r x) = r F(x)$ for each rational $r$.
2. If $\lVert F(x) \rVert \le B$ for $\lVert x \rVert \le 1$, show that $F$ is continuous.
3. If $F$ is continuous, show that $F$ is linear. Deduce that an additive map that is bounded on the unit ball is a bounded linear map.
:::

::: exercise exr:bsp-clarkson-1936 {level=4 source=clarkson1936}
Clarkson [@clarkson1936] defined uniformly convex spaces and showed that $L^p$ is one for $1 < p < \infty$. This exercise shows that the condition is stronger than strict convexity.

1. Show that a strictly convex normed space of finite dimension is uniformly convex.
2. On $\ell^1$ let $N(x) = \lVert x \rVert_1 + \lVert x \rVert_2$. Show that $N$ is a norm equivalent to $\lVert \cdot \rVert_1$, and that it is strictly convex.
3. Show that $\ell^1$ with $N$ is not uniformly convex. Use $x = \frac1n (e_1 + \dots + e_n)$ and $y = \frac1n (e_{n+1} + \dots + e_{2n})$.
:::

::: exercise exr:bsp-compute {level=2 compute=true}
With the package of @alg:bsp-faber, find the Faber-Schauder coefficients of $x^2$ and of $e^x$ up to level $12$. For each level $n \le 12$, find $\lVert f - L_n f \rVert_\infty$ and the ratio of two errors at neighbouring levels. Compare with @exr:bsp-faber-rates.
:::

::: exercise exr:bsp-lean {level=2 lean=true}
In Lean with Mathlib, let `p : ℝ≥0∞` with `[Fact (1 ≤ p)]`. Prove `CompleteSpace (lp (fun _ : ℕ => ℝ) p)`, the case of real sequences in @thm:bsp-ellp-complete.
:::

::: lean exr:bsp-lean
:::
