---
title: Exercises
---

::: exercise exr:msrd-cubic {level=1}
Find the critical points and the critical values of $f(x, y) = x^3 - 3x + y^2$. For which $c$ is the set $f \leq c$ a manifold with boundary by @prop:msrd-sublevel?
:::

::: exercise exr:msrd-constant {level=1}
Let $f \colon M \to N$ be constant, $M \neq \varnothing$. Find the critical points and the critical values, also for $\dim N = 0$. Does $f$ have the class that @thm:msrd-morse-sard asks for?
:::

::: exercise exr:msrd-saddle {level=1}
Find the regular values of $f(x, y) = x^2 - y^2$, and describe each level set. Is the level of the critical value a manifold?
:::

::: exercise exr:msrd-determinant {level=1}
Let $\det \colon \mathbb{R}^{2 \times 2} \to \mathbb{R}$. Find the critical points and the critical values. For which $c$ is $\det^{-1}(c)$ a submanifold by the regular level set theorem, and of which dimension?
:::

::: exercise exr:msrd-line {level=2}
Let $f \colon \mathbb{R} \to \mathbb{R}$ be differentiable at each point. The derivative need not be continuous. Show that the values $f(x)$ with $f'(x) = 0$ form a set of measure zero.
:::

::: exercise exr:msrd-square-curve {level=2}
1. Let $\gamma \colon [0, 1] \to \mathbb{R}^2$ be of class $C^1$. Show by a count of squares that its image has measure zero.
2. Map $\sum_j 2b_j 3^{-j} \in K$ to the point $\bigl( \sum_j b_{2j-1}2^{-j}, \sum_j b_{2j}2^{-j} \bigr)$. Extend this map to a continuous map of $[0, 1]$ onto $[0, 1]^2$.
:::

::: exercise exr:msrd-middle-parts {level=2}
Let $0 < r < \frac12$. Start with $[0, 1]$ and keep of each interval of length $\ell$ the first and the last part of length $r\ell$. Let $K_r$ be the Cantor set that remains, so $K_{1/3} = K$. Show that $K_r + K_r = [0, 2]$ if $r \geq \frac13$, and that $K_r + K_r$ has measure zero if $r < \frac13$.
:::

::: exercise exr:msrd-onto {level=2}
Let $\dim M < \dim N$ and $N \neq \varnothing$. Show that no map $M \to N$ of class $C^1$ is onto. Give an example that shows that this is false if $M$ is not second countable.
:::

::: exercise exr:msrd-polynomial {level=2}
Show that a real polynomial in one variable of degree $d \geq 1$ has at most $d - 1$ critical values. For which $d$ does each polynomial of degree $d$ have one? Find a polynomial of degree $4$ with three critical values.
:::

::: exercise exr:msrd-shifts {level=2}
Let $f_j \colon M_j \to \mathbb{R}^n$, $j = 1, 2, \dots$, be smooth maps from smooth manifolds. Show that there is an $a \in \mathbb{R}^n$ such that $a + q$ is a regular value of all $f_j$ for all $q \in \mathbb{Q}^n$. What does this say about one function and its levels $a + j$ with $j \in \mathbb{Z}$?
:::

::: exercise exr:msrd-sum-of-m {level=3}
Let $m \geq 2$. For $0 \leq i \leq m - 1$ let $K_i$ be the set of the sums $\sum_{n \geq 1} \varepsilon_n 2^{i - mn}$ with $\varepsilon_n \in \{0, 1\}$.

1. Show that $K_0 + K_1 + \dots + K_{m-1} = [0, 1]$.
2. Let $C$ be the set of @sec:msrd-sharp. Construct an increasing function $g_i \colon \mathbb{R} \to \mathbb{R}$ of class $C^{m-1}$ with $g_i(C) = K_i$ whose derivatives of the orders $1, \dots, m - 1$ are $0$ on $C$.
3. Find a function of class $C^{m-1}$ on $\mathbb{R}^m$ whose critical values contain $[0, 1]$.
:::

::: exercise exr:msrd-planes {level=3}
Let $S \subseteq \mathbb{R}^3$ be an embedded smooth surface. A plane is given by an equation $x \cdot a = c$ with $(a, c) \in S^2 \times \mathbb{R}$.

1. Fix $a$. Show that for almost every $c$ the plane cuts $S$ in a smooth curve or not at all.
2. Show that the pairs $(a, c)$ whose plane is tangent to $S$ at some point have measure zero in $S^2 \times \mathbb{R}$.
:::

::: exercise exr:msrd-one-more {level=3}
1. Let $F \colon M \to \mathbb{R}^N$ be an injective immersion. Show that $M$ has an embedding in $\mathbb{R}^{N+1}$ with a closed image, whose first $N$ coordinates are $F$.
2. Show that $\mathbb{R}^2 \setminus \{0\}$ has an embedding in $\mathbb{R}^2$, but none with a closed image.
:::

::: exercise exr:msrd-dense-embeddings {level=3}
Let $M$ be a compact smooth $n$-manifold, $N \geq 2n + 1$, $f \colon M \to \mathbb{R}^N$ smooth and $\varepsilon > 0$. Show that there is a smooth embedding $F \colon M \to \mathbb{R}^N$ with $|F(p) - f(p)| < \varepsilon$ for all $p$.
:::

::: exercise exr:msrd-connected {level=3}
Let $U \subseteq \mathbb{R}^m$ be open, $f \colon U \to \mathbb{R}$ a function and $A \subseteq U$ a connected set of critical points of $f$.

1. Let $f$ be of class $C^m$ with $m \geq 1$. Show that $f$ is constant on $A$.
2. Let $f$ be only of class $C^1$, and let $A$ be the image of a continuous curve of finite length. Show that $f$ is constant on $A$.
:::

::: exercise exr:msrd-hoelder {level=4 source=norton1986}
Let $k \geq 1$ and $0 < \beta \leq 1$. A function is of class $C^{k,\beta}$ if it is of class $C^k$ and each point has a neighbourhood on which $|D(x) - D(y)| \leq c|x - y|^\beta$ for each partial derivative $D$ of order $k$, with a constant $c$. Let $f \colon U \to \mathbb{R}$ be of class $C^{k,\beta}$ on an open set $U \subseteq \mathbb{R}^m$, and let $A$ be a set of critical points of $f$. Suppose that for each $\varepsilon > 0$ there are countably many sets $D_j$ that cover $A$ with $\sum_j (\operatorname{diam} D_j)^{k+\beta} < \varepsilon$. Show that $f(A)$ has measure zero.
:::

::: exercise exr:msrd-random {level=2 compute=true}
Let $f(x, y)$ be the sum of the terms $a_{kl} \cos(kx + ly) + b_{kl} \sin(kx + ly)$ over the integers $k, l$ with $0 < |k| + |l| \leq 3$, one pair from $(k, l)$ and $(-k, -l)$. The $24$ coefficients are independent normal random numbers. Use @alg:msrd-critical-values for $100$ such functions on the torus.

1. How many critical points do the functions have?
2. What is the smallest difference between two critical values of one function?
3. Why is the number of critical points even if all of them are nondegenerate?
:::

::: exercise exr:msrd-lean {level=2 lean=true}
Mathlib contains the case $m = n$ of @thm:msrd-morse-sard as `addHaar_image_eq_zero_of_det_fderivWithin_eq_zero`. Use it to prove that a function of one variable maps the zeros of its derivative to a set of measure zero.

```lean
open MeasureTheory in
example {f : ℝ → ℝ} {s : Set ℝ} (h : ∀ x ∈ s, HasDerivWithinAt f 0 s x) :
    volume (f '' s) = 0 := by
  sorry
```
:::

## Talk about it

1. Explain to a friend who knows calculus why the heights at which a path is level fill no interval. Use a drawing with short steps.
2. The set of critical points can be large, and the set of critical values is always small. Which examples of this chapter show the difference best?
3. Whitney's function climbs along an arc of critical points (@fig:msrd-whitney-arc). Would a person who walks along the arc on the graph notice it? What does the length of the arc say?

Project: write a program that draws the paths of @fig:msrd-whitney-arc up to step $6$, coloured by the value of the function. Measure the quotients $|f(x) - f(y)|/|x - y|$ for pairs of points in different squares, and compare them with the bound of @sec:msrd-sharp.
