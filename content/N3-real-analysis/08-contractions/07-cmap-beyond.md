---
title: Fixed points without contraction
---

The contraction principle asks for a uniform factor $L < 1$, and @ex:cmap-no-fixed-point showed that the weaker condition $d(f(x), f(y)) < d(x, y)$ does not suffice on $\mathbb{R}$. On a compact space it does. Compactness replaces the uniform factor, as it replaced uniform bounds in Chapters 4 and 5.

::: proposition prop:cmap-edelstein (Edelstein's theorem)
Let $X$ be a nonempty compact metric space, and let $f \colon X \to X$ satisfy
$$ d(f(x), f(y)) < d(x, y) \qquad \text{for all } x, y \in X \text{ with } x \ne y . $$
Then $f$ has exactly one fixed point $p$, and for each $x_0 \in X$ the iterates $f^n(x_0)$ converge to $p$.
:::

::: proof
The map $f$ is a Lipschitz map with the constant $1$, so it is continuous, and so is $g(x) = d(x, f(x))$. By @thm:mcont-extreme-value, $g$ has a minimum at some point $p$. If $f(p) \ne p$, then
$$ g(f(p)) = d(f(p), f(f(p))) < d(p, f(p)) = g(p) , $$
which contradicts the choice of $p$. So $f(p) = p$. If $q$ is a second fixed point, then $d(p, q) = d(f(p), f(q)) < d(p, q)$ unless $p = q$. The convergence of the iterates is @exr:cmap-edelstein-iterates.
:::

::: lean prop:cmap-edelstein
:::

The theorem gives no rate of convergence, and the iterates can be slow.

::: example ex:cmap-sine (Iterates of the sine)
Let $f = \sin$ on $X = [0, 1]$. By the mean value theorem, $|\sin x - \sin y| = |\cos \xi| \, |x - y|$ for some $\xi$ between $x$ and $y$, and $|\cos \xi| < 1$ unless $\xi = 0$. So $|\sin x - \sin y| < |x - y|$ for $x \ne y$, and the iterates converge to the fixed point $0$. Since $\sin'(0) = 1$, the sine is not a contraction of $[0, 1]$. From $x_0 = 1$, the values $x_{10}$, $x_{100}$ and $x_{1000}$ are about $0.463$, $0.169$ and $0.0546$. They are close to $\sqrt{3/n}$, and the error shrinks like $n^{-1/2}$, not like $L^n$.
:::

## Brouwer's theorem

Chapter 6 found a fixed point of each continuous map $f \colon [0, 1] \to [0, 1]$ with the intermediate value theorem (@ex:mcon-fixed-point). No condition on distances was needed. The price is that the fixed point need not be unique, as for the identity, and the iterates need not find it. For $f(x) = 1 - x$ the iterates from $x_0 = 0$ jump between $0$ and $1$, while the fixed point is $\tfrac12$.

The interval is the closed unit ball of $\mathbb{R}$. Brouwer proved the same statement in each dimension [@brouwer1911].

::: theorem thm:cmap-brouwer (Brouwer's fixed point theorem)
Let $\bar B$ be the closed unit ball of $\mathbb{R}^n$. Each continuous map $f \colon \bar B \to \bar B$ has a fixed point.
:::

The proof for $n \ge 2$ needs tools that this volume does not build. The volume on topology, G1, proves the case $n = 2$ with the fundamental group, and the general case with homology. The result is a topological property of the ball (@def:mcont-topological-property), so it holds for each set homeomorphic to $\bar B$, such as a closed square or a closed triangle. The volume on functional analysis, N7, extends it to compact convex sets of Banach spaces, which is Schauder's theorem, and uses it for differential equations whose right sides are continuous and not Lipschitz.

The three theorems of this chapter answer different questions. The contraction principle gives a unique fixed point, a method and an error bound, under a strong condition. Edelstein's theorem gives the same without the error bound, under a weaker condition and with compactness. Brouwer's theorem gives existence only, under the weakest condition, and its proofs give no method that is fast in general.

::: check chk:cmap-beyond
1. Does $f(x) = \sqrt{x^2 + 1}$ satisfy the condition of @prop:cmap-edelstein on $[0, 10]$? Why does the proposition not apply?
2. Give a continuous map of $[0, 1]$ into itself with exactly three fixed points.
3. Does each continuous map of the circle into itself have a fixed point?
:::

## Contractions in R^n {#sec:cmap-link-n2 link=N2}

N2 proved the fixed point theorem for a [[contraction]] of a closed set of $\mathbb{R}^n$ (@thm:contraction-rn). A closed set of $\mathbb{R}^n$ is complete, so this is the case $X = E$ of @thm:cmap-banach, with the same proof. N2 found contraction constants from a bound on the derivative on a closed ball (@prop:inv-derivative-contraction), and used the principle to prove the inverse function theorem (@thm:inverse-function). The proof solves $f(x) = y$ as the fixed point of $x \mapsto x + Df(a)^{-1} (y - f(x))$ on a small ball. Chapter 11 of this volume repeats that proof for maps between Banach spaces, with @cor:cmap-invertible-open for the inverse of the derivative.
