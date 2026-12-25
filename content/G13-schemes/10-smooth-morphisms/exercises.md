---
title: Exercises
---

::: exercise exr:smo-seven {level=1}
Compute $f(a + \varepsilon)$ for $f = x^7$ and for $f = x^7 - x$, for all $a \in \mathbb{F}_7$. At which points of $\mathbb{A}^1$ over $\mathbb{F}_7$ are the two morphisms $x \mapsto f(x)$ étale?
:::

::: exercise exr:smo-double-point {level=1}
Let $B = k[x]/(x^2)$. Find $\Omega_{B/k}$ and its dimension over $k$ if $k$ has characteristic $2$, and if it has characteristic $3$. For which characteristics is $\Omega_{B/k}$ a free $B$-module?
:::

::: exercise exr:smo-nodal-five {level=1}
Let $X$ be the curve $y^2 = x^3 + x^2$ over $\mathbb{F}_5$. Find all points of $X$ over $\overline{\mathbb{F}}_5$ at which $X$ is not smooth. Find the tangent vectors at $(0, 0)$ and at $(-1, 0)$.
:::

::: exercise exr:smo-cubic-quintic {level=1}
1. Find the canonical sheaves of a smooth cubic curve and of a smooth quintic curve in $\mathbb{P}^2_k$.
2. For which primes $p$ is the curve $x_0^5 + x_1^5 + x_2^5 = 0$ smooth over $\mathbb{F}_p$?
:::

::: exercise exr:smo-quadratic-rings {level=2}
Let $d$ be an integer that is not a square, and $B = \mathbb{Z}[\sqrt{d}]$.

1. Find $\Omega_{B/\mathbb{Z}}$, the number of its elements, and its length as an abelian group.
2. Over which primes is $\operatorname{Spec} B \to \operatorname{Spec}\mathbb{Z}$ étale?
3. Do the same for $\mathbb{Z}[\frac{1 + \sqrt{5}}{2}]$, and compare with $\mathbb{Z}[\sqrt{5}]$.
:::

::: exercise exr:smo-conic-three {level=2}
Let $X \subset \mathbb{P}^2_{\mathbb{Z}}$ be the conic $x^2 + y^2 = 3z^2$. Find the bad primes of $X$ and of its affine part $z \neq 0$, that is, the primes $p$ whose fibre is not smooth of relative dimension $1$. Find also all points at which $X \to \operatorname{Spec}\mathbb{Z}$ is not smooth.
:::

::: exercise exr:smo-etale-field {level=2}
Let $k$ be a field and $X \to \operatorname{Spec} k$ a morphism of finite type. Show that it is étale exactly when $X$ is a disjoint union of finitely many schemes $\operatorname{Spec} K_i$, where the $K_i$ are finite separable extensions of $k$.
:::

::: exercise exr:smo-composition {level=2}
Prove part 2 of @prop:smo-permanence.
:::

::: exercise exr:smo-product-map {level=2}
Let $k$ be a field and $m : \mathbb{A}^2_k \to \mathbb{A}^1_k$ the morphism $(x, y) \mapsto xy$. Show that $m$ is smooth of relative dimension $1$ outside the origin, and not smooth at the origin. Then find the points at which $(x, y) \mapsto x^2y$ is smooth.
:::

::: exercise exr:smo-products {level=2}
Let $X$ and $Y$ be schemes over $S$, and let $p$ and $q$ be the projections of $X \times_S Y$.

1. Show that $\Omega_{X \times_S Y/S} \cong p^\ast\Omega_{X/S} \oplus q^\ast\Omega_{Y/S}$.
2. Let $X$ and $Y$ be smooth over a field $k$, of relative dimensions $a$ and $b$. Show that $\omega_{X \times Y} \cong p^\ast\omega_X \otimes q^\ast\omega_Y$. What is $\omega$ for $\mathbb{P}^1_k \times \mathbb{P}^1_k$?
:::

::: exercise exr:smo-lean {level=2 lean=true}
State and prove in Lean that the module of differentials of a polynomial ring $R[x_i : i \in I]$ over $R$ is free.
:::

::: lean exr:smo-lean
:::

::: exercise exr:smo-fifty {level=2 compute=true}
1. Find the bad primes of the $50$ curves $y^2 + y = x^3 + ax + b$ with $-2 \le a \le 2$ and $0 \le b \le 9$. For how many of them is $3$ bad? How many have only one bad prime?
2. Show that $p$ is bad exactly when $p$ divides $64a^3 + 27(4b + 1)^2$.
:::

::: exercise exr:smo-open-diagonal {level=3}
1. Let $f : X \to S$ be locally of finite type. Show that $f$ is unramified exactly when the diagonal $\Delta : X \to X \times_S X$ is an open immersion.
2. Let $i : Y \to X$ be a closed immersion that is étale. Show that $i$ is also an open immersion.
:::

::: exercise exr:smo-etale-maps {level=3}
Let $X$ and $Y$ be étale over $S$. Show that each $S$-morphism $h : X \to Y$ is étale. Which part of the hypothesis on $Y$ does the proof use?
:::

::: exercise exr:smo-not-reduced {level=3}
Let $k = \mathbb{F}_p(t)$, let $X = \operatorname{Spec} k[x, y]/(x^p - ty^p)$, and let $U \subset X$ be the open set $y \neq 0$.

1. Find the local rings of $U$, and show that $U$ is regular of dimension $1$. Is $X$ regular at the origin?
2. Let $k' = k(t^{1/p})$. Show that $U \times_k \operatorname{Spec} k'$ is not reduced, and that $X$ is smooth over $k$ at no point.
3. Now let $k = \mathbb{F}_p(s, t)$. Show that the projective curve $x^p + sy^p + tz^p = 0$ in $\mathbb{P}^2_k$ is regular and nowhere smooth.
:::

::: exercise exr:smo-section {level=3}
Let $X \to S$ be smooth of relative dimension $d$, let $\sigma : S \to X$ be a section, and let $x = \sigma(s)$. Show that there are an open neighbourhood $U$ of $x$ and étale coordinates $g_1, \dots, g_d$ on $U$ such that $\sigma(S) \cap U$ is the closed subscheme $g_1 = \dots = g_d = 0$ of $U$.
:::

::: exercise exr:smo-dense {level=3}
1. Let $k$ be perfect and $X$ a reduced scheme that is locally of finite type over $k$. Show that the points at which $X$ is smooth over $k$ form a dense open set.
2. Give a reduced scheme of dimension $1$ over $\mathbb{F}_p(t)$ for which this set is empty.
:::

::: exercise exr:smo-minkowski {level=4 source=minkowski1891}
Let $X$ be a connected scheme, not empty, and $f : X \to \operatorname{Spec}\mathbb{Z}$ a finite étale morphism.

1. Let $x \in X$ be a closed point over the prime $p$. Show that $\mathcal{O}_{X,x}$ is a discrete valuation ring with the maximal ideal $(p)$. Write $X$ near $x$ by $n$ equations in $n$ variables, and use the regular ring $\mathbb{Z}[x_1, \dots, x_n]$.
2. Show that $X = \operatorname{Spec}\mathcal{O}_K$ for a number field $K$, and that no prime is ramified in $K$.
3. Use a theorem of number theory to show that $f$ is an isomorphism. So $\operatorname{Spec}\mathbb{Z}$ has no connected finite étale cover of degree more than $1$.
:::

## Talk about it

1. "Regular is a property of a space, and smooth is a property of a family." Explain this to a friend with $\operatorname{Spec}\mathbb{Z}[i]$ and with $x^p = t$.
2. The derivative of $x^p$ is $0$ in characteristic $p$, but $x^p$ is not constant. Which statements of analysis fail for this reason? Which statements of this chapter need a perfect field?
3. A topologist calls a map a covering if it is locally a product with a discrete space. What does "étale" keep of this, and what does it give up?

Project: choose a curve $y^2 = x^3 + ax + b$ with integers $a$ and $b$, and find its bad primes with the program. At each singular point find the tangent vectors and the form of degree $2$ in the equation at this point. Is it a product of two linear forms over $\mathbb{F}_p$, over $\mathbb{F}_{p^2}$, or is it a square? Make a table for ten curves.
