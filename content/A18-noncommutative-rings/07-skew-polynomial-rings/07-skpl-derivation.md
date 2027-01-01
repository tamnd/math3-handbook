---
title: Derivations and simple rings
---

A differential operator ring $R[x; \delta]$ over a $\mathbb{Q}$-algebra is simple when $R$ has no proper nonzero ideals stable under $\delta$ and $\delta$ is not inner. This gives a second proof that the Weyl algebras are simple.

## Two conditions

In this section $R$ is a ring, $\delta$ a derivation of $R$, and $S = R[x; \delta]$, so $x r = r x + \delta(r)$. An ideal $J$ of $R$ is a $\delta$-ideal if $\delta(J) \subseteq J$. The ring $R$ is $\delta$-simple if $R \neq 0$ and its only $\delta$-ideals are $0$ and $R$. The derivation $\delta$ is inner if there is $a \in R$ with $\delta(r) = a r - r a$ for all $r \in R$. We keep this sign in the whole chapter.

Induction on $n$ gives the Leibniz rule in $S$:
$$ \begin{aligned} x^n r &= \sum_{m=0}^{n} \binom{n}{m} \delta^m(r) \, x^{n-m} \\ &= r x^n + n \, \delta(r) \, x^{n-1} + (\text{terms of degree} < n - 1) . \end{aligned} $$ {#eq:skpl-leibniz}
The step multiplies by $x$ on the left and uses $x \, \delta^m(r) = \delta^m(r) x + \delta^{m+1}(r)$ and Pascal's rule.

Both conditions are needed for $S$ to be simple. If $J$ is a $\delta$-ideal with $0 \neq J \neq R$, then the set $J[x]$ of the $\sum_i j_i x^i$ with all $j_i \in J$ is an ideal of $S$. It is closed under left multiplication by $x$, since $x j x^i = j x^{i+1} + \delta(j) x^i$, and under right multiplication by $r \in R$, by @eq:skpl-leibniz. It is proper and nonzero. If $\delta(r) = a r - r a$, then $z = x - a$ satisfies $z r = r x + \delta(r) - a r = r x - r a = r z$, and $z x = x z$ since $x a = a x + \delta(a) = a x$. So $z$ is central, and $S z$ is an ideal. The leading coefficient of $g z$ is the leading coefficient of $g$, so every nonzero element of $S z$ has degree $\geq 1$, and $1 \notin S z$. So $S z$ is a proper nonzero ideal.

## The theorem

::: theorem thm:skpl-derivation-simple (Simple differential operator rings) {lean="none: Mathlib has no ring R[x; δ] with a derivation"}
Let $R$ be a ring in which $n \cdot 1$ is a unit for every integer $n \geq 1$, that is, a $\mathbb{Q}$-algebra. Let $\delta$ be a derivation of $R$. If $R$ is $\delta$-simple and $\delta$ is not inner, then $R[x; \delta]$ is a simple ring.
:::

::: proof
Let $S = R[x; \delta]$. Since $R \neq 0$, also $S \neq 0$. Let $I \neq 0$ be an ideal of $S$, and let $n$ be the least degree of the nonzero elements of $I$. Let $L$ be the set of the leading coefficients of the elements of $I$ of degree $n$, together with $0$.

*$L$ is a $\delta$-ideal.* Let $f = \sum_{i \leq n} a_i x^i \in I$. As in the proof of @thm:skpl-hilbert, $f + g$ and $r f$ show that $L$ is closed under sums and left multiplication. Since $\sigma = 1$, $f r$ has degree $\leq n$ and the coefficient $a_n r$ of $x^n$, by @eq:skpl-leibniz. So $L$ is an ideal of $R$. Next,
$$ x f - f x = \sum_{i \leq n} \bigl( a_i x + \delta(a_i) \bigr) x^i - \sum_{i \leq n} a_i x^{i+1} = \sum_{i \leq n} \delta(a_i) \, x^i \in I . $$
Its coefficient of $x^n$ is $\delta(a_n)$, so $\delta(L) \subseteq L$. Since $L \neq 0$ and $R$ is $\delta$-simple, $L = R$, and $1 \in L$. So $I$ contains an element $f$ of degree $n$ with leading coefficient $1$.

*The case $n = 0$.* Then $f = 1 \in I$, and $I = S$.

*The case $n \geq 1$.* Write $f = x^n + c \, x^{n-1} + f_1$ with $c \in R$ and $f_1$ zero or of degree $< n - 1$. For $r \in R$, the element $f r - r f$ lies in $I$. By @eq:skpl-leibniz,
$$ f r - r f = \bigl( n \, \delta(r) + c r - r c \bigr) x^{n-1} + (\text{terms of degree} < n - 1) . $$
It has degree $< n$, so it is $0$ by the choice of $n$. Thus $n \, \delta(r) = r c - c r$ for all $r$. Let $a = -n^{-1} c$, where $n^{-1}$ is the inverse of $n \cdot 1$, a central element. Then $a r - r a = n^{-1} (r c - c r) = \delta(r)$, so $\delta$ is inner. This contradicts the hypothesis, so $n = 0$ and $I = S$.
:::

The hypothesis on the integers is needed. In characteristic $p > 0$ the element $x^p$ can be central, and @exr:skpl-char-p gives a $\delta$-simple ring with $\delta$ not inner such that $R[x; \delta]$ is not simple.

## The Weyl algebras once more

::: example ex:skpl-weyl-simple (The Weyl algebras are simple)
Let $k$ be a field of characteristic $0$. By @eq:skpl-weyl-iterated, $A_n = R[\partial_n; \delta]$ with $R = A_{n-1}[x_n]$ and $\delta = \partial / \partial x_n$. We show by induction on $n \geq 1$ that $A_n$ is simple, starting from $A_0 = k$.

*$R$ is $\delta$-simple.* We have $R \neq 0$. Let $J \neq 0$ be a $\delta$-ideal, and let $g \in J$ be nonzero of least degree $m$ in $x_n$, with leading coefficient $b \in A_{n-1}$. If $m \geq 1$, then $\delta(g) \in J$ has degree $m - 1$ and leading coefficient $m b \neq 0$, since $m$ is a unit in $k$. This contradicts the choice of $g$, so $m = 0$ and $g \in A_{n-1}$. Then $J \cap A_{n-1}$ is a nonzero ideal of $A_{n-1}$. This ring is simple by the induction hypothesis, so $1 \in J$ and $J = R$.

*$\delta$ is not inner.* If $\delta(r) = a r - r a$ for all $r$, then $1 = \delta(x_n) = a x_n - x_n a = 0$, since $x_n$ is central in $R$. But $1 \neq 0$ in $R$.

So $A_n$ is simple by @thm:skpl-derivation-simple. This is part 2 of @thm:weya-simple, with a new proof. With $\sigma = 1$, @thm:skpl-hilbert and @prop:skpl-domain give by the same induction that $A_n$ is left and right Noetherian and a domain, in every characteristic. These are the statements of @thm:weya-noetherian and part 1 of @thm:weya-simple. The ring $R = A_{n-1}[x_n]$ is Noetherian and a domain by the case $\delta = 0$ of the same results.
:::

::: check chk:skpl-derivation

1. Find all $\delta$-ideals of $k[x]$ for $\delta = x \, d/dx$, in characteristic $0$.
2. Let $R = M_2(k)$ and $\delta(r) = e r - r e$ with $e = \bigl( \begin{smallmatrix} 1 & 0 \\ 0 & 0 \end{smallmatrix} \bigr)$. Find a central element of $R[x; \delta]$ of degree $1$.
:::
