---
title: Degree and division
---

The degree of a product is the sum of the degrees when $R$ is a domain and $\sigma$ is one to one. Over a division ring we divide with remainder on one side, and on both sides when $\sigma$ is onto.

## The degree

In this section $R$ is a ring, $\sigma$ a ring endomorphism, $\delta$ a $\sigma$-derivation and $S = R[x; \sigma, \delta]$. Let $f = \sum_i r_i x^i \neq 0$ in $S$. Its degree $\deg f$ is the largest $n$ with $r_n \neq 0$, and $r_n$ is its leading coefficient. The element $0$ has no degree. By induction on $n$,
$$ x^n r = \sigma^n(r) \, x^n + (\text{terms of degree} < n) \qquad (r \in R) . $$ {#eq:skpl-xn-r}
The step is $x \cdot \sigma^{n-1}(r) x^{n-1} = \sigma^n(r) x^n + \delta(\sigma^{n-1}(r)) x^{n-1}$, and $x$ times a term of degree $< n - 1$ has degree $< n$.

::: proposition prop:skpl-domain (Leading terms and domains) {lean="none: Mathlib has no ring R[x; σ, δ] with a skew derivation"}
Let $R$ be a ring, $\sigma$ a ring endomorphism of $R$, $\delta$ a $\sigma$-derivation and $S = R[x; \sigma, \delta]$.

1. Let $f, g \in S$ be nonzero with degrees $m, n$ and leading coefficients $a, b$. Then $f g = a \sigma^m(b) x^{m+n} + (\text{terms of degree} < m + n)$.
2. If $R$ is a domain and $\sigma$ is one to one, then $\deg(f g) = \deg f + \deg g$ for nonzero $f, g$, and $S$ is a domain.
:::

::: proof

1. Write $f = a x^m + f_1$ and $g = b x^n + g_1$, with $f_1, g_1$ zero or of smaller degree. By @eq:skpl-xn-r, $a x^m \cdot b x^n = a \sigma^m(b) x^{m+n} + (\text{lower terms})$. The products $a x^m g_1$, $f_1 b x^n$ and $f_1 g_1$ have degree $< m + n$ by @eq:skpl-xn-r.
2. Since $b \neq 0$ and $\sigma$ is one to one, $\sigma^m(b) \neq 0$, and $a \sigma^m(b) \neq 0$ since $R$ is a domain. So part 1 gives the degree, and $f g \neq 0$. Also $S \neq 0$, since $R \neq 0$.
:::

The condition on $\sigma$ is needed. Let $k$ be a field and let $\sigma$ be the endomorphism of $k[u]$ with $\sigma(u) = 0$, so $\sigma(f) = f(0)$. Let $\delta(f) = \bigl( f - f(0) \bigr) / u$. You can check @eq:skpl-twisted-leibniz for $\delta$. In $k[u][v; \sigma, \delta]$ we get $v u = \sigma(u) v + \delta(u) = 1$, so the product $v u$ of an element of degree $1$ in $v$ and an element of degree $0$ has degree $0$. This is the case $q = 0$ of the quantum Weyl algebra of @sec:skpl-quantum-weyl.

A division ring $D$ is a domain, and every ring endomorphism $\sigma$ of $D$ is one to one, since its kernel is an ideal that does not contain $1$. So over $D$ the degree formula holds with no condition on $\sigma$.

## Division with remainder

::: proposition prop:skpl-division (Division with remainder) {lean="none: Mathlib has no division with remainder for skew polynomials"}
Let $D$ be a division ring, $\sigma$ a ring endomorphism of $D$, $\delta$ a $\sigma$-derivation and $S = D[x; \sigma, \delta]$.

1. For $f, g \in S$ with $g \neq 0$ there are unique $q, r \in S$ with $f = q g + r$, and $r = 0$ or $\deg r < \deg g$.
2. Every left ideal of $S$ has the form $S g$. So $S$ is left Noetherian.
3. If $\sigma$ is onto, then for $f, g \in S$ with $g \neq 0$ there are unique $q', r' \in S$ with $f = g q' + r'$, and $r' = 0$ or $\deg r' < \deg g$. Every right ideal has the form $g S$, and $S$ is right Noetherian.
:::

::: proof

1. *Existence.* We use induction on the degree of $f$. If $f = 0$ or $\deg f < \deg g$, take $q = 0$ and $r = f$. Otherwise let $a x^m$ and $b x^n$ be the leading terms of $f$ and $g$, with $m \geq n$. Then $\sigma^{m-n}(b) \neq 0$, and we put $c = a \, \sigma^{m-n}(b)^{-1}$. By @prop:skpl-domain, $c x^{m-n} g$ has the leading term $c \sigma^{m-n}(b) x^m = a x^m$. So $f - c x^{m-n} g$ is $0$ or has degree $< m$. By induction it is $q_1 g + r$ with $r$ as required, and $f = (c x^{m-n} + q_1) g + r$.

*Uniqueness.* Let $q g + r = q_1 g + r_1$, both with remainders as required. Then $(q - q_1) g = r_1 - r$. If $q \neq q_1$, the left side has degree $\geq \deg g$ by @prop:skpl-domain, and the right side is $0$ or has degree $< \deg g$. This is impossible, so $q = q_1$ and $r = r_1$.

2. Let $L$ be a left ideal. If $L = 0$, then $L = S \cdot 0$. Otherwise let $g \in L$ be nonzero of least degree. For $f \in L$, part 1 gives $f = q g + r$, and $r = f - q g \in L$. By the choice of $g$, $r = 0$. So $L = S g$. Every left ideal is finitely generated, so $S$ is left Noetherian (A4, @thm:noeth-equivalent, for left ideals).

3. The proof of part 1 works on the other side with one change. The leading term of $g \, c x^{m-n}$ is $b \sigma^n(c) x^m$ by @prop:skpl-domain. We need $b \sigma^n(c) = a$, that is, $\sigma^n(c) = b^{-1} a$. Since $\sigma$ is onto, so is $\sigma^n$, and such a $c$ exists. Uniqueness and the right ideals follow as in parts 1 and 2.
:::

If $\sigma$ is not onto, division on the right can fail. In the ring $K[t; \sigma]$ of Chapter 2, with $K = k(s)$ and $\sigma(s) = s^2$, try to write $s t = t q' + r'$ with $r' \in K$. Then $q'$ has degree $0$, and $t q' = \sigma(q') t$. So $\sigma(q') = s$, but $s$ is not of the form $c(s^2)$ with $c \in K$, since $\sigma(K) = k(s^2)$ consists of the even rational functions. @prop:oreq-one-sided is the case $\delta = 0$ of part 1.

## Conjugation as the twist

::: example ex:skpl-conjugate (Division with complex conjugation)
Let $\sigma$ be complex conjugation on $\mathbb{C}$, and $S = \mathbb{C}[x; \sigma]$. So $x z = \bar z x$ for $z \in \mathbb{C}$, and $x^2 z = z x^2$. We divide $f = x^3$ by $g = x + i$ on the left. The steps of the proof give the remainders
$$ x^3 - x^2 g = -i x^2 , \qquad -i x^2 + i x \, g = x , \qquad x - g = -i . $$
Here $x^2 g = x^3 + i x^2$, since $x^2 i = i x^2$, and $i x g = i x^2 + i x i = i x^2 - i^2 x = i x^2 + x$, since $x i = -i x$. So $x^3 = (x^2 - i x + 1)(x + i) - i$. On the right the steps are the same in form, and they give $x^3 = (x + i)(x^2 + i x + 1) - i$. The two quotients differ. @fig:skpl-division draws the left division.
:::

::: figure fig:skpl-division {fig=a18-skpl-division width=0.85}
Left division of $x^3$ by $x + i$ in $\mathbb{C}[x; \sigma]$. Each row holds the coefficients of a remainder, and each step lowers the degree by one.
:::

::: check chk:skpl-division

1. In $\mathbb{C}[x; \sigma]$ with complex conjugation, find $q$ and $r$ with $x^2 = q (x - i) + r$.
2. Let $S = K[t; \sigma]$ as in Chapter 2. Is $S t$ a two-sided ideal?
3. Why does uniqueness in part 1 of @prop:skpl-division fail for $D$ replaced by $\mathbb{Z}/4$, $\sigma = 1$, $\delta = 0$?
:::
