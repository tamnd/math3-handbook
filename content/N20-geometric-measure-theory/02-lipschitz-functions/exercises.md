---
title: Exercises
---

The norms are Euclidean if nothing else is said, and $n, N \ge 1$.

::: exercise exr:lipf-constants {level=1}
Find $\operatorname{Lip}(f)$ for $f(x) = \sin x$ on $\mathbb{R}$, for $f(x) = |x|^2$ on the closed unit ball of $\mathbb{R}^n$, and for $f(x) = \max(x_1, \dots, x_n)$ on $\mathbb{R}^n$.
:::

::: exercise exr:lipf-opening-constant {level=1}
Let $g$ be the function of @ex:lipf-slopes. With $u = \sin^2 \theta$ show $|\nabla g|^2 = 1 - 6u + 13u^2 - 8u^3$ away from $0$. Find $\operatorname{Lip}(g)$.
:::

::: exercise exr:lipf-tent {level=1}
Let $l > 0$ and let $f = 0$ on $A = \{0, l\} \subset \mathbb{R}$. Find $F^+$ and $F^-$ for $L = 1$, and the largest value of $\int_0^l F(x) \, dx$ among the extensions $F$ with the constant $1$.
:::

::: exercise exr:lipf-square {level=1}
Let $Q = [-1, 1]^2$. Where is the distance from $F$ not differentiable for $F = Q$, and where for $F = \partial Q$?
:::

::: exercise exr:lipf-chain {level=2}
Let $u \colon \mathbb{R}^n \to \mathbb{R}$ and $h \colon \mathbb{R} \to \mathbb{R}$ be Lipschitz.

1. Let $Z \subset \mathbb{R}$ have measure $0$. Show that $Du(x) = 0$ at almost every point $x$ of $u^{-1}(Z)$. Begin with $n = 1$ and @thm:cvar-lipschitz-null.
2. Show $D(h \circ u)(x) = h'(u(x)) \, Du(x)$ at almost every $x$. The right side is $0$ where $Du(x) = 0$, also if $h'(u(x))$ does not exist.
:::

::: exercise exr:lipf-limits {level=2}
Let the maps $f_j \colon \mathbb{R}^n \to \mathbb{R}^N$ have the constant $L$, and let $f_j(x) \to f(x)$ for all $x$. Show that $f$ has the constant $L$ and that the convergence is uniform on compact sets. Must $Df_j$ converge to $Df$ almost everywhere?
:::

::: exercise exr:lipf-modulus {level=2}
Let $\omega \colon [0, \infty) \to [0, \infty)$ be nondecreasing with $\omega(0) = 0$ and $\omega(s + t) \le \omega(s) + \omega(t)$. Let $A \ne \varnothing$ be a subset of a metric space $X$, and let $|f(a) - f(b)| \le \omega(d(a, b))$ for $a, b \in A$. Extend $f$ to $X$ with the same inequality. Show with $\omega(t) = t^2$ and $X = \mathbb{R}$ that the condition on $\omega(s + t)$ cannot be left out.
:::

::: exercise exr:lipf-maxnorm {level=2}
Give the plane of the $x$ the maximum norm. Let $A$ consist of $(-1, 1)$, $(1, -1)$ and $(1, 1)$, and let $f$ map $A$ onto the corners of an equilateral triangle of side $2$ in the Euclidean plane. Show that $f$ has the constant $1$, but has no extension to $A \cup \{0\}$ with the constant $1$. What is the smallest possible constant?
:::

::: exercise exr:lipf-level {level=2}
Let $f \colon \mathbb{R}^n \to \mathbb{R}^N$ be Lipschitz and $c \in \mathbb{R}^N$. Show $Df = 0$ at almost every point of $\{f = c\}$. What follows for two Lipschitz maps on the set where they are equal?
:::

::: exercise exr:lipf-monotone {level=2}
Let $f \colon [a, b] \to \mathbb{R}$ be nondecreasing. Show with @thm:ldiff-vitali-lemma that the difference quotients of $f$ are bounded near almost every point. Conclude that $f$ is differentiable almost everywhere.
:::

::: exercise exr:lipf-convex {level=2}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be convex. Show that $f$ is bounded on each ball, that it is Lipschitz on each ball, and that it is differentiable almost everywhere.
:::

::: exercise exr:lipf-touching {level=2}
Show that a Whitney cube $Q$ of an open set in $\mathbb{R}^n$ has a common point with at most $6^n - 4^n$ other Whitney cubes. How many are these in the plane?
:::

::: exercise exr:lipf-random {level=2 compute=true}
Let $f(x)$ be the distance of $x$ from the circle with the center $(\frac12, \frac12)$ and the radius $\frac14$. Take $k = 10, 40, 160, 640$ random points of the unit square as data. For $L = 1$ compute the largest values of $F^+ - F^-$ and of $|\frac12 (F^+ + F^-) - f|$ on a grid of $101 \times 101$ points, and the constant of the data. Compare with the bound $F^+(x) - F^-(x) \le 2L \, d(x, A)$, which you prove first.
:::

::: exercise exr:lipf-dense-poles {level=3}
Let $\varphi$ be the function of @ex:lipf-poles for $n = 2$, and let $q_1, q_2, \dots$ be the points of $\mathbb{Q}^2$. Show that $\varphi \in W^{1,2}(\mathbb{R}^2)$ and that $\sum_j 2^{-j} \varphi(x - q_j)$ converges in $W^{1,2}(\mathbb{R}^2)$. Show that no function that is equal to the sum almost everywhere is bounded near any point.
:::

::: exercise exr:lipf-sequence {level=3}
Let $a_1 > a_2 > \dots$ tend to $0$, and let $c_1, c_2, \dots$ be real numbers.

1. Show that there is $g \in C^1(\mathbb{R})$ with $g(a_j) = c_j$ for all $j$ if and only if the numbers $c_j$ and the slopes $s_j = \frac{c_j - c_{j+1}}{a_j - a_{j+1}}$ both converge.
2. Let the $a_j$ be the numbers $2^{-i} + 8^{-i}$ with the values $8^{-i}$ and the numbers $2^{-i}$ with the value $0$, $i \ge 1$. Show $\frac{c_j}{a_j} \to 0$. Is there a function $g$ as in part 1?
:::

::: exercise exr:lipf-mixed {level=3}
Construct a Lipschitz function $f \colon \mathbb{R} \to \mathbb{R}$ such that each of the sets $\{f' = 1\}$ and $\{f' = -1\}$ meets every open interval in a set of positive measure.
:::

::: exercise exr:lipf-lean {level=3 lean=true}
In Lean with Mathlib, let `A` be a nonempty set in a pseudometric space `X`, and let `f` have the constant `L ≥ 0` on `A`. Let `F x` be the greatest lower bound of the numbers `f a + L * dist x a`, `a ∈ A`. Prove that `F = f` on `A`, that `F` has the constant `L`, and that `F` is the largest extension with this constant.
:::

::: exercise exr:lipf-c11 {level=4 source=stein1970}
Let $F \subseteq \mathbb{R}^n$ be closed and nonempty, and let $f \colon F \to \mathbb{R}$, $L \colon F \to \mathbb{R}^n$ and $M \ge 0$ satisfy
$$ |f(b) - f(a) - L(a) \cdot (b - a)| \le M|b - a|^2 , \qquad |L(b) - L(a)| \le M|b - a| \qquad \text{for all } a, b \in F . $$ {#eq:lipf-c11}
Show that there is $g \in C^1(\mathbb{R}^n)$ with $g = f$ and $\nabla g = L$ on $F$ such that $\nabla g$ has the constant $C M$, where $C$ depends only on $n$. Show also that the conditions are necessary for such a function $g$, up to the constant.
:::

## Talk about it

1. A friend says: "Almost every point is good, so the bad points do not matter." Give one answer from the line and one from measures.
2. You know a function at $100$ points. Which extension of this chapter do you use, and for which purpose?
3. Which proof of Rademacher's theorem do you find easier to remember, and why?

Project: extend a map from ten points of the plane into the plane to a fine grid with @alg:lipf-ball-step, and draw the image of the grid. Does the order of the points matter?
