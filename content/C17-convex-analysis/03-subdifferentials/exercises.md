---
title: Exercises
---

::: exercise exr:cvsd-two-corners {level=1}
Find $\partial f(t)$ for each $t \in \mathbb{R}$, where $f(t) = \lvert t \rvert + \lvert t - 1 \rvert$. Where is $f$ minimal?
:::

::: exercise exr:cvsd-euclidean-norm {level=1}
Find the subdifferential of the Euclidean norm on $\mathbb{R}^n$ at $0$ and at $x \ne 0$.
:::

::: exercise exr:cvsd-eps-abs {level=1}
Let $\varepsilon > 0$. Find $\partial_\varepsilon \lvert \cdot \rvert (0)$ and $\partial_\varepsilon \iota_{[0, 1]}(0)$ on $\mathbb{R}$.
:::

::: exercise exr:cvsd-three-pairs {level=1}
In $\mathbb{R} \times \mathbb{R}$, decide whether each set is cyclically monotone. For the one that is, find $f$ by @eq:cvsd-rockafellar with $(x_0, y_0) = (0, 0)$.

1. $\{ (0, 1), (1, 2), (2, 0) \}$.
2. $\{ (0, 0), (1, 1), (2, 1) \}$.
:::

::: exercise exr:cvsd-hilbert-j {level=1}
Let $H$ be a Hilbert space, with $H^*$ read as $H$ by the Riesz-Fréchet theorem. Show that $J(x) = \{ x \}$ for each $x$.
:::

::: exercise exr:cvsd-support-subdifferential {level=2}
Let $C$ be a nonempty closed convex subset of a normed space $X$, and let $\sigma_C(y) = \sup_{x \in C} \langle x, y \rangle$ on $X^*$.

1. Let $y \in X^*$ and let $x \in C$ have $\langle x, y \rangle = \sigma_C(y)$. Show that $x$, read in $X^{**}$, lies in $\partial \sigma_C(y)$.
2. Let $X = c_0$, let $C$ be its closed unit ball, and let $y = (2^{-n}) \in \ell^1 = X^*$. Show that $\partial \sigma_C(y) = \{ (1, 1, 1, \dots) \}$ in $\ell^\infty = X^{**}$, and that this element is not in $c_0$.
:::

::: exercise exr:cvsd-max-eigenvalue {level=2}
On the space of symmetric $n \times n$ matrices with $\langle A, B \rangle = \operatorname{tr}(A B)$, let $\lambda(A)$ be the largest eigenvalue. Show that $\partial \lambda(A) = \operatorname{conv} \{ v v^{\mathsf T} : \lVert v \rVert = 1 , \ A v = \lambda(A) v \}$. Find $\partial \lambda(I)$ for $n = 2$.
:::

::: exercise exr:cvsd-total-variation {level=2}
Let $T(u) = \sum_{i=1}^{n-1} \lvert u_{i+1} - u_i \rvert$ on $\mathbb{R}^n$. Write $T = \lVert D \cdot \rVert_1$ with a matrix $D$, and find $\partial T(u)$ with @cor:cvsd-chain-rule. Give $\partial T(0, 0, 1)$.
:::

::: exercise exr:cvsd-caristi {level=2}
Let $(E, d)$ be a nonempty complete metric space, let $\varphi \colon E \to [0, \infty)$ be lower semicontinuous, and let $T \colon E \to E$ have $d(x, T x) \le \varphi(x) - \varphi(T x)$ for all $x$. Show with @thm:cvsd-ekeland that $T$ has a fixed point.
:::

::: exercise exr:cvsd-eps-parabola-halfplane {level=2 compute=true}
Let $A$ be the set of @ex:cvsd-sum-fails. Write a program that tests $(1, -c) \in \partial_\varepsilon \iota_A(0)$ by the largest value of $s - c s^2$ on a grid of $s \in [-10, 10]$ with step $10^{-5}$. Find by bisection the least $c$ for $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$, and compare with @sec:cvsd-epsilon.
:::

::: exercise exr:cvsd-three-sums {level=2}
Let $f_1, f_2, f_3$ be convex on a locally convex space, and let $f_1$ and $f_2$ be finite and continuous at a point of $\operatorname{dom} f_3$. Show that $\partial (f_1 + f_2 + f_3) = \partial f_1 + \partial f_2 + \partial f_3$.
:::

::: exercise exr:cvsd-derivative-continuous {level=2}
Let $f$ be convex on an open interval $I$, and let $D \subseteq I$ be the set where $f$ is differentiable. Show that $f'$ is continuous on $D$.
:::

::: exercise exr:cvsd-unbounded {level=2}
1. Find $\partial \iota_{[0, 1]}(0)$ on $\mathbb{R}$. It is not bounded.
2. Let $f$ be convex on a normed space with $f \le M$ on $B(x, r)$. Show without @thm:cvsd-max-formula that $\lVert y \rVert \le (M - f(x))/r$ for $y \in \partial f(x)$.
:::

::: exercise exr:cvsd-small-derivative {level=3}
Let $f \colon X \to \mathbb{R}$ be Fréchet differentiable and bounded below on a Banach space $X$. Show that for each $\varepsilon > 0$ some $z$ has $f(z) \le \inf f + \varepsilon$ and $\lVert f'(z) \rVert \le \varepsilon$.

Hint: use @thm:cvsd-ekeland with $\lambda = 1$, and test part 3 with $w = z + t h$.
:::

::: exercise exr:cvsd-max-norm-frechet {level=3}
Show that the norm of $C[0, 1]$ is Fréchet differentiable at no point.

Hint: use @sec:cvsd-max-formula for the Gâteaux points, and @thm:cvsd-smulian with $\lVert \delta_s - \delta_t \rVert = 2$ for $s \ne t$.
:::

::: exercise exr:cvsd-ell-one-uncountable {level=3}
Let $I$ be an uncountable set. Show that the norm of $\ell^1(I)$ is Gâteaux differentiable at no point.

Hint: each $x \in \ell^1(I)$ has countably many coordinates that are not $0$. Find two bounded functionals in $\partial \lVert \cdot \rVert (x)$.
:::

::: exercise exr:cvsd-ekeland-complete {level=3}
Let $(E, d)$ be a metric space in which the conclusion of @thm:cvsd-ekeland holds for each proper, lower semicontinuous $f$ that is bounded below. Show that $E$ is complete.

Hint: for a Cauchy sequence $(x_n)$ with no limit, use $f(x) = 2 \lim_n d(x, x_n)$.
:::

::: exercise exr:cvsd-dual-frechet-reflexive {level=3}
Let $X$ be a Banach space whose dual norm is Fréchet differentiable at each $y \ne 0$ in $X^*$. Show that $X$ is reflexive.

Hint: apply @thm:cvsd-smulian in the normed space $X^*$ to a sequence in $X \subseteq X^{**}$, and use @thm:csep-james.
:::

::: exercise exr:cvsd-lean {level=2 lean=true}
In Lean with Mathlib, let $E$ be a real normed space and $f \colon E \to \mathbb{R}$. Let $g_1, g_2 \colon E \to \mathbb{R}$ be continuous linear maps with $f(x_i) + g_i(y - x_i) \le f(y)$ for all $y$. Prove that $0 \le (g_1 - g_2)(x_1 - x_2)$.
:::

## Talk about it

- The sum rule needs a point of continuity, and the formula of Hiriart-Urruty and Phelps needs none. What does each formula cost to use in a problem with constraints?
- Ekeland's principle gives a point, but no way to compute it. Discuss what the proof would need to become a method.
- Mazur's theorem gives Gâteaux points of a convex function on $\ell^1$, and Asplund's theorem gives no Fréchet points there. Which property of the dual makes the difference?
