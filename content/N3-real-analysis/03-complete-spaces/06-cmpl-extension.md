---
title: Extending maps to the completion
---

A function on a dense set often has one natural extension to the whole space. The function $q \mapsto 2^q$ on the rational numbers is defined by roots and powers, and its values at the rationals near $\sqrt 2$ suggest a value for $2^{\sqrt 2}$. This section shows when such an extension exists and is unique. The condition is uniform continuity.

A map $f \colon A \to Y$ between metric spaces is [uniformly continuous]{.idx} when for each $\varepsilon > 0$ there is a $\delta > 0$ with $d_Y(f(a), f(a')) < \varepsilon$ for all $a, a' \in A$ with $d(a, a') < \delta$. For real functions this is @def:uniformly-continuous, and Chapter 5 studies these maps in general. Each isometric embedding is uniformly continuous, with $\delta = \varepsilon$. We need one property of them here: a uniformly continuous map sends Cauchy sequences to Cauchy sequences. Indeed, if $(a_n)$ is a Cauchy sequence and $\delta$ belongs to $\varepsilon$, then $d(a_m, a_n) < \delta$ for $m$ and $n$ large, and so $d_Y(f(a_m), f(a_n)) < \varepsilon$.

::: theorem thm:cmpl-extension (Extension of uniformly continuous maps)
Let $A$ be a dense subset of a metric space $X$, let $Y$ be a complete metric space, and let $f \colon A \to Y$ be uniformly continuous. Then there is exactly one uniformly continuous map $g \colon X \to Y$ with $g(a) = f(a)$ for each $a \in A$. For each $x \in X$ and each sequence $a_n \in A$ with $a_n \to x$,
$$ g(x) = \lim_{n \to \infty} f(a_n) . $$
:::

::: proof
Let $x \in X$. Since $A$ is dense, @thm:mtop-closure-limits gives a sequence $a_n \in A$ with $a_n \to x$. This sequence is a Cauchy sequence by @prop:cmpl-cauchy-bounded, so $(f(a_n))$ is a Cauchy sequence of $Y$, and it has a limit since $Y$ is complete. The limit does not depend on the sequence. If also $b_n \to x$ with $b_n \in A$, then the mixed sequence $a_1, b_1, a_2, b_2, \dots$ converges to $x$. So its image under $f$ converges, and its two subsequences $(f(a_n))$ and $(f(b_n))$ have the same limit. We define $g(x)$ as this limit. For $x \in A$ the constant sequence gives $g(x) = f(x)$.

The map $g$ is uniformly continuous. Let $\varepsilon > 0$, and let $\delta$ belong to $\varepsilon$ for $f$. Let $d(x, x') < \delta$, and choose $a_n \to x$ and $a'_n \to x'$ in $A$. Then $d(a_n, a'_n) \to d(x, x') < \delta$, so $d(a_n, a'_n) < \delta$ for $n$ large, and then $d_Y(f(a_n), f(a'_n)) < \varepsilon$. In the limit $d_Y(g(x), g(x')) \le \varepsilon$. So $\delta$ belongs to $2\varepsilon$ for $g$.

For uniqueness, let $h \colon X \to Y$ be uniformly continuous with $h = f$ on $A$. If $a_n \to x$ with $a_n \in A$, then $d(a_n, x) < \delta$ for large $n$ gives $d_Y(h(a_n), h(x)) < \varepsilon$, so $h(a_n) \to h(x)$. But $h(a_n) = f(a_n) \to g(x)$. So $h(x) = g(x)$.
:::

::: lean thm:cmpl-extension
:::

The proof of uniqueness used only that $h$ keeps the limits of sequences. So the extension is unique even among the continuous maps of Chapter 5. The theorem fails without uniform continuity, as the next example shows.

::: example ex:cmpl-no-extension (Continuous maps without an extension)
1. On $A = \mathbb{Q}$, a dense subset of $\mathbb{R}$, let $f(q) = 0$ for $q < \sqrt 2$ and $f(q) = 1$ for $q > \sqrt 2$. Each rational number has an interval about it on which $f$ is constant, so $f$ keeps the limits of sequences in $\mathbb{Q}$. But the approximations of $\sqrt 2$ from below and from above have the limits $0$ and $1$ under $f$, so no extension keeps the limits at $\sqrt 2$.
2. On $A = (0, 1]$, dense in $[0, 1]$, the function $f(x) = 1/x$ is continuous, and it has no extension to $[0, 1]$ with real values that keeps limits, since $f(1/n) = n$ has no limit.
:::

## The powers of 2

The extension theorem defines powers with real exponents. For a rational number $q = k/m$ with $m \ge 1$, let $2^q$ be the positive $m$-th root of $2^k$ (@thm:reals-nth-root). It does not depend on the way $q$ is written as a fraction, and the rules $2^{q + r} = 2^q 2^r$ and $2^q < 2^r$ for $q < r$ hold for rational exponents.

::: example ex:cmpl-power-extension (Extending $2^q$ to real exponents)
On the dense subset $A = \mathbb{Q} \cap [0, 1]$ of $[0, 1]$, the map $q \mapsto 2^q$ is uniformly continuous. First, $2^{1/n} \le 1 + \tfrac1n$, since $(1 + \tfrac1n)^n \ge 1 + n \cdot \tfrac1n = 2$ by the binomial theorem. Now let $p < q$ be rational numbers in $[0, 1]$ with $q - p < \tfrac1n$. Then
$$ 0 < 2^q - 2^p = 2^p (2^{q - p} - 1) < 2 \big(2^{1/n} - 1\big) \le \tfrac2n . $$
So $\delta = \tfrac1n$ belongs to $\varepsilon = \tfrac2n$. By @thm:cmpl-extension there is exactly one uniformly continuous function on $[0, 1]$ that agrees with $2^q$ at the rational points, as in @fig:cmpl-extension. Its value at $x$ is the limit of $2^{a_n}$ for any rational $a_n \to x$.
:::

::: figure fig:cmpl-extension {fig=n3-cmpl-extension width=0.45}
The values $2^q$ at the rational numbers $q$ of $[0, 1]$ with denominator at most $12$, drawn as dots. They lie on one curve, the graph of the extension $2^x$, which fills the gaps between them.
:::

The same argument works on each bounded interval, and gives $2^x$ for each real $x$. N1 defines $2^x = \exp(x \ln 2)$ instead (@def:real-power). The function $\exp(x \ln 2)$ agrees with $2^q$ at the rational points and is uniformly continuous on $[0, 1]$, so by the uniqueness part of the theorem the two definitions agree.

## Uniqueness of the completion

We now prove part 2 of @thm:cmpl-completion-exists. Let $(Y, j)$ be a completion of $X$. The map $f = j \circ \iota^{-1}$ is defined on the dense subset $\iota(X)$ of $\widehat{X}$ and takes values in the complete space $Y$. It is an isometric embedding, so it is uniformly continuous. By @thm:cmpl-extension it extends to a map $\varphi \colon \widehat{X} \to Y$ with $\varphi \circ \iota = j$, and $\varphi$ is unique. The map $\varphi$ is an isometric embedding: for $\xi, \eta \in \widehat{X}$ choose $\iota(x_n) \to \xi$ and $\iota(y_n) \to \eta$. Then
$$ d_Y(\varphi(\xi), \varphi(\eta)) = \lim d_Y(j(x_n), j(y_n)) = \lim d(x_n, y_n) = \lim \widehat{d}(\iota(x_n), \iota(y_n)) = \widehat{d}(\xi, \eta) . $$
Its image $\varphi(\widehat{X})$ is isometric to $\widehat{X}$, so it is complete, and it is closed in $Y$ by @thm:cmpl-closed-subspace. It contains the dense set $j(X)$, so it contains the closure of $j(X)$, which is $Y$. So $\varphi$ is onto, and it is an isometry.

::: check chk:cmpl-extension
1. Does the function $f(q) = q^2$ on $\mathbb{Q}$ extend to a uniformly continuous function on $\mathbb{R}$? Does it extend on $\mathbb{Q} \cap [0, 1]$?
2. Show that $f(x) = \sin(1/x)$ on $(0, 1]$ has no continuous extension to $[0, 1]$.
3. Let $f \colon A \to Y$ be an isometric embedding of a dense subset $A$ of $X$ into a complete space $Y$. Show that its extension $g$ is an isometric embedding of $X$.
:::
