---
title: Pointwise limits of continuous functions
---

A uniform limit of continuous functions is continuous (@thm:nsp-uniform-limit). A pointwise limit need not be. In @fig:baire-class-one the continuous functions $f_n(x) = \tfrac{2}{\pi} \arctan(nx)$ converge at each point to a function that jumps at $0$. Baire asked how bad such a limit can be. His answer is that it is continuous at the points of a residual set.

::: figure fig:baire-class-one {fig=n3-baire-class-one width=0.6}
The continuous functions $f_n(x) = \tfrac{2}{\pi} \arctan(nx)$ on $[-1, 1]$ for $n = 1, 4, 16, 64$. At each point they converge to the function that is $-1$ for $x < 0$, $0$ at $0$ and $1$ for $x > 0$ (thick). The limit is continuous at each point except $0$.
:::

::: definition def:baire-class-one (Baire class one)
Let $X$ be a metric space. A function $f \colon X \to \mathbb{R}$ is of **Baire class one** when there are continuous functions $f_n \colon X \to \mathbb{R}$ with $f_n(x) \to f(x)$ for each $x \in X$.
:::

::: lean def:baire-class-one
:::

Baire called the continuous functions the functions of class zero. A continuous function is also of class one, with $f_n = f$ for each $n$.

::: example ex:baire-class-one (Functions of Baire class one)
1. The limit of @fig:baire-class-one is of Baire class one.
2. Let $F$ be a closed set of a metric space $X$, and let $f_n(x) = \max(0, 1 - n \, d(x, F))$. Each $f_n$ is continuous, with values in $[0, 1]$. For $x \in F$, $f_n(x) = 1$. For $x \notin F$, $d(x, F) > 0$ since $F$ is closed, and $f_n(x) = 0$ once $n > 1/d(x, F)$. So the indicator function $\mathbf{1}_F$ is of Baire class one. An example is the function $\mathbf{1}_C$ of the Cantor set in @ex:baire-continuity-sets.
3. Let $f$ be differentiable on an open interval $I$, and let $[c, d] \subseteq I$ with $d + \delta \in I$ for some $\delta > 0$. For $n > 1/\delta$ the functions $g_n(x) = n \big( f(x + \tfrac1n) - f(x) \big)$ are continuous on $[c, d]$, and $g_n(x) \to f'(x)$ by @def:derivative. So $f'$ is of Baire class one on $[c, d]$.
:::

The proof of the theorem of Baire on such limits uses closed sets on which the $f_n$ stay close together.

::: theorem thm:baire-class-one (Baire's theorem on limits of continuous functions)
Let $X$ be a complete metric space, and let $f \colon X \to \mathbb{R}$ be of Baire class one. Then the set of the points where $f$ is continuous is a dense $G_\delta$ set of $X$. In particular it is residual.
:::

::: proof
Let $G_n$ be the open sets of @thm:baire-continuity-points. The set of points of continuity is $\bigcap_n G_n$, a $G_\delta$ set. By @thm:baire-category it is dense if each $G_n$ is dense. Fix $n$, put $\delta = \tfrac{1}{4n}$, and let $W$ be a nonempty open set. We find a point of $G_n$ in $W$.

Let $f_m \to f$ at each point, with each $f_m$ continuous. For $N \ge 1$ let
$$ F_N = \{ x \in X : |f_m(x) - f_k(x)| \le \delta \text{ for all } m, k \ge N \} . $$
Each set $\{ x : |f_m(x) - f_k(x)| \le \delta \}$ is closed, since $f_m - f_k$ is continuous. So $F_N$ is closed, as an intersection of closed sets. At each $x$ the sequence $(f_m(x))$ converges, so it is a Cauchy sequence, and $x \in F_N$ for some $N$. So $X = \bigcup_N F_N$. By part 3 of @cor:baire-category the set $\bigcup_N \operatorname{int} F_N$ is dense, so it meets $W$. Choose $N$ and a point $x_0$ with $x_0 \in W \cap \operatorname{int} F_N$, and an $r > 0$ with $B(x_0, r) \subseteq W \cap F_N$.

On $B(x_0, r)$ we have $|f_m - f_N| \le \delta$ for all $m \ge N$. Let $m \to \infty$: then $|f - f_N| \le \delta$ on $B(x_0, r)$. The function $f_N$ is continuous at $x_0$, so there is an $r' \le r$ with $|f_N(y) - f_N(x_0)| < \delta$ for $y \in B(x_0, r')$. For $y, z \in B(x_0, r')$,
$$ |f(y) - f(z)| \le |f(y) - f_N(y)| + |f_N(y) - f_N(x_0)| + |f_N(x_0) - f_N(z)| + |f_N(z) - f(z)| < 4 \delta = \tfrac1n . $$
So $x_0 \in G_n \cap W$, and $G_n$ is dense.
:::

The proof uses completeness only through @cor:baire-category, so the theorem holds in each Baire space. Applied to the closed subsets of $X$, it gives a test for class one (@exr:baire-class-one-closed).

## Derivatives

The third example above gives a fact about derivatives that does not mention limits.

::: corollary cor:baire-derivative (Points of continuity of a derivative)
Let $f$ be differentiable on an open interval $I$. Then $f'$ is continuous at each point of a dense $G_\delta$ set of $I$. In particular $f'$ is continuous at uncountably many points of each subinterval.
:::

::: proof
By @thm:baire-continuity-points, applied to $f' \colon I \to \mathbb{R}$, the points of continuity of $f'$ form a $G_\delta$ set of $I$. Let $(c', d')$ be an open interval inside $I$ with $c' < d'$, and choose $c < d$ with $[c, d] \subseteq (c', d')$. By the third part of @ex:baire-class-one, the restriction of $f'$ to $[c, d]$ is of Baire class one, and $[c, d]$ is complete. By @thm:baire-class-one this restriction is continuous at the points of a dense set of $[c, d]$, so at some point of $(c, d)$. At a point of the open interval $(c, d)$, continuity of the restriction is continuity of $f'$. So each subinterval contains a point of continuity of $f'$, and the set of these points is dense. It is uncountable in each subinterval by @exr:baire-dense-g-delta.
:::

::: example ex:baire-derivatives (Derivatives and their points of continuity)
1. Let $f(x) = x^2 \sin(1/x)$ for $x \ne 0$ and $f(0) = 0$, as in @pit:fs-chord-straddle. Then $f'(0) = 0$, and $f'(x) = 2x \sin(1/x) - \cos(1/x)$ for $x \ne 0$. The derivative exists at each point, and it is discontinuous at $0$, since $\cos(1/x)$ takes the values $1$ and $-1$ near $0$. It is continuous at each $x \ne 0$, in agreement with @cor:baire-derivative.
2. The Dirichlet function $\mathbf{1}_{\mathbb{Q}}$ is continuous at no point (@prop:cont-dirichlet). By @thm:baire-class-one it is not of Baire class one on $\mathbb{R}$. So it is not a pointwise limit of continuous functions, and by @cor:baire-derivative it is not the derivative of a function on $\mathbb{R}$.
:::

Darboux's theorem gives another property of derivatives: they take all values between two of their values (@prop:darboux). The Dirichlet function fails this test as well. The corollary of this section is of a different nature. It allows jumps of the derivative at many points, but only at the points of a meagre set.

The Dirichlet function is a limit of limits of continuous functions. For each $x$,
$$ \mathbf{1}_{\mathbb{Q}}(x) = \lim_{m \to \infty} \lim_{n \to \infty} \big( \cos(m! \, \pi x) \big)^{2n} . $$
If $x = p/q$, then $m! \, x$ is an integer for $m \ge q$, and the inner limit is $1$. If $x$ is irrational, then $m! \, x$ is never an integer, $|\cos(m! \, \pi x)| < 1$, and the inner limit is $0$. Baire put such functions in class two, and the classes continue through all the countable ordinals [@kechris1995].

::: check chk:baire-class-one
1. Find continuous functions $f_n$ on $\mathbb{R}$ that converge at each point to the function that is $1$ at $0$ and $0$ elsewhere.
2. In the proof of @thm:baire-class-one, why is the set $F_N$ closed?
3. Is the function $\mathbf{1}_{\mathbb{Z}}$ the derivative of a function on $\mathbb{R}$? Use @prop:darboux.
:::
