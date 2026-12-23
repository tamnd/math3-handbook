---
title: The bounded inverse theorem
---

Chapter 3 built inverses of operators by hand, and it found one to one operators such as $V$ whose inverses are not bounded. In those examples the range was not closed. The open mapping theorem shows that an inverse defined on all of a Banach space is always bounded.

::: theorem thm:omap-bounded-inverse (Bounded inverse theorem)
Let $X$ and $Y$ be Banach spaces, and let $T \in B(X, Y)$.

1. If $T$ is a bijection, then $T^{-1}$ is bounded.
2. If $T$ is one to one and its range is closed, then $T$ is bounded below.
:::

::: proof
1. By part 2 of @thm:omap-open-mapping, $x = T^{-1} y$ has $\lVert x \rVert \le c \lVert y \rVert$.
2. The range $R$ is a closed subspace of $Y$, so it is a Banach space. Part 1 applies to $T \colon X \to R$, and $\lVert x \rVert \le \lVert T^{-1} \rVert \, \lVert T x \rVert$.
:::

::: lean thm:omap-bounded-inverse
:::

Part 1 is the **bounded inverse theorem**, and part 2 is the converse of @thm:bop-closed-range promised in Chapter 3. Together they say that a one to one operator between Banach spaces has a closed range exactly when it is bounded below. When $T$ has a kernel, part 2 of @thm:omap-open-mapping chooses a good solution in each class $x + \ker T$. In the example of Section 5.3 the kernel of $D$ is the constants, and the best constant $\frac32$ comes from the best choice in each class $V g + C$.

For example, let $\varphi \in C[0, 1]$, and let $(M_\varphi f)(x) = \varphi(x) f(x)$ on $L^2[0, 1]$. If the zeros of $\varphi$ form a null set, then $M_\varphi$ is one to one. If $|\varphi| \ge c > 0$ on $[0, 1]$, then $\lVert M_\varphi f \rVert \ge c \lVert f \rVert$, and the range is closed. Now let the zeros of $\varphi$ form a null set, and let $\varphi(x_0) = 0$. Then for each $\varepsilon > 0$ there is an interval $I$ about $x_0$ with $|\varphi| < \varepsilon$ on $I$. The function $f = \mathbb{1}_I / \sqrt{|I|}$ has $\lVert f \rVert = 1$ and $\lVert M_\varphi f \rVert \le \varepsilon$. So $M_\varphi$ is not bounded below, and by part 2 its range is not closed. The operator $M$ of Chapter 3 is the case $\varphi(x) = x$.

## Comparing norms

Two norms on a vector space are equivalent if each is bounded by a constant times the other.

::: proposition prop:omap-equivalent-norms (Two complete norms)
Let $\lVert \cdot \rVert_a$ and $\lVert \cdot \rVert_b$ be norms on a vector space $X$, and let $X$ be complete for both. If $\lVert x \rVert_b \le C \lVert x \rVert_a$ for all $x$, then the two norms are equivalent.
:::

::: proof
The identity from $(X, \lVert \cdot \rVert_a)$ to $(X, \lVert \cdot \rVert_b)$ is a bounded bijection between Banach spaces. Its inverse is bounded by @thm:omap-bounded-inverse, so $\lVert x \rVert_a \le C' \lVert x \rVert_b$.
:::

::: lean prop:omap-equivalent-norms
:::

On $C[0, 1]$ we have $\lVert f \rVert_1 \le \lVert f \rVert_\infty$, and the max norm is complete. So the proposition can decide the completeness of $\lVert \cdot \rVert_1$ on $C[0, 1]$, as @exr:omap-l1-incomplete asks you to check.

## The Fourier coefficients of an integrable function

For $f \in L^1[-\pi, \pi]$ let $a_k$ and $b_k$ be its Fourier coefficients, with the factor $\frac{1}{\pi}$ as in N3, and let $F f = (a_0, a_1, b_1, a_2, b_2, \ldots)$. Then $|a_k|, |b_k| \le \frac{1}{\pi} \lVert f \rVert_1$, so $F$ is a bounded operator into $\ell^\infty$ with $\lVert F \rVert \le \frac{1}{\pi}$.

::: proposition prop:omap-fourier-not-onto (The Fourier map is not onto)
The map $F$ is a one to one operator from $L^1[-\pi, \pi]$ into $c_0$, and it is not onto $c_0$.
:::

::: proof
*Into $c_0$.* The indicator function of an interval $[c, d]$ has $a_k = (\sin k d - \sin k c)/(k \pi)$ and $b_k = (\cos k c - \cos k d)/(k \pi)$ for $k \ge 1$, and these tend to $0$. So $F$ maps the step functions into $c_0$. The step functions are dense in $L^1[-\pi, \pi]$ by @thm:lsp-dense, $F$ is bounded, and $c_0$ is closed in $\ell^\infty$. So $F$ maps $L^1[-\pi, \pi]$ into $c_0$.

*One to one.* Let $F f = 0$, and let $G(x) = \int_{-\pi}^x f$. Then $G$ is continuous with $G(-\pi) = 0 = \pi a_0 = G(\pi)$. An integration by parts shows that the coefficients $a_k$ and $b_k$ of $G$ are $0$ for $k \ge 1$. By @thm:hilb-trig-complete, $G$ is constant, so $G = 0$, and $f = G' = 0$ almost everywhere by @thm:ldiff-lebesgue-differentiation. @exr:omap-fourier-injective gives the details.

*Not onto.* If $F$ were onto $c_0$, then @thm:omap-bounded-inverse would give a constant $C$ with $\lVert f \rVert_1 \le C \lVert F f \rVert_\infty$ for all $f$. The Dirichlet kernel $D_n = 1 + 2 \sum_{k=1}^n \cos k t$ of @eq:baire-dirichlet-kernel has $a_k = 2$ for $0 \le k \le n$ and all other coefficients $0$. So $\lVert F D_n \rVert_\infty = 2$, while $\lVert D_n \rVert_1 = 2 \pi L_n \to \infty$ by @eq:baire-lebesgue-constants.
:::

::: lean prop:omap-fourier-not-onto
:::

The first part is the Riemann-Lebesgue lemma. The proof that $F$ is not onto finds no particular null sequence outside the range of $F$. The coefficients of functions in $L^1$ tend to $0$ at many rates, as @fig:omap-fourier shows.

::: figure fig:omap-fourier {fig=n7-omap-fourier width=0.7}
The largest of $|a_k|$ and $|b_k|$ for three functions of $L^1[-\pi, \pi]$, on a logarithmic scale: $|t|$ (about $1/k^2$), the indicator function of $[0, \pi]$ (about $1/k$) and $|t|^{-1/2}$ (about $1/\sqrt{k}$). The null sequence $1 / \log(k + 1)$ tends to $0$ more slowly than all three. The picture does not claim that this sequence lies outside the range.
:::

## Each separable Banach space is a quotient of $\ell^1$

::: proposition prop:omap-quotient-ell1 (Quotients of $\ell^1$)
Let $X \ne \{0\}$ be a separable Banach space. There is a closed subspace $M$ of $\ell^1$ such that $\ell^1 / M$ is isomorphic to $X$.
:::

::: proof
The unit sphere of $X$ is separable, as a subset of a separable metric space. Let $(x_k)$ be dense in it, and let $T a = \sum_k a_k x_k$ for $a \in \ell^1$. The series converges absolutely, and $\lVert T a \rVert \le \lVert a \rVert_1$. Let $y \in B_X$ with $y \ne 0$, and let $\varepsilon > 0$. Choose $k$ with $\lVert x_k - y / \lVert y \rVert \rVert < \varepsilon$. Then $a = \lVert y \rVert e_k$ lies in the unit ball of $\ell^1$, and $\lVert T a - y \rVert < \varepsilon$. So the closure of $T(B_{\ell^1})$ contains $B_X$, and step 2 of the proof of @thm:omap-open-mapping, with $\delta = 1$, shows that $T$ is onto.

Let $M$ be the kernel of $T$, a closed subspace. The map $\tilde T [a] = T a$ is well defined on $\ell^1 / M$, linear and bijective. It is bounded, since $\lVert T a \rVert = \lVert T (a - m) \rVert \le \lVert a - m \rVert_1$ for each $m \in M$. The space $\ell^1 / M$ is a Banach space by @thm:bsp-ellp-complete and @thm:bsp-quotient-banach. By @thm:omap-bounded-inverse, $\tilde T$ is an isomorphism (@def:bsp-isomorphism).
:::

::: lean prop:omap-quotient-ell1
:::

In fact $\tilde T$ keeps the norm (@exr:omap-quotient-isometric).

::: check chk:omap-bounded-inverse
1. The Volterra operator $V$ on $L^2[0, 1]$ is bounded and one to one, and its inverse is not bounded. Why does this not contradict @thm:omap-bounded-inverse?
2. On $\ell^1$, $\lVert x \rVert_\infty \le \lVert x \rVert_1$. Show that the two norms are not equivalent. What follows for $(\ell^1, \lVert \cdot \rVert_\infty)$?
3. Let $D x = (x_k / k)$ on $\ell^2$. Show that $D$ is one to one with a dense range. Is it onto?
:::
