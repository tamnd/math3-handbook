---
title: A simple domain
---

A6 proved that $A_1(k)$ is simple when $k$ has characteristic $0$ (@prop:artw-weyl-simple). Here we prove two facts for every $n$. The first, that $A_n(k)$ has no zero divisors, holds over every field and uses the symbols of @sec:weya-filtrations. The second, simplicity, uses brackets and needs characteristic $0$. In characteristic $p$ the ring has a large center, and the center gives proper ideals.

## Domain and simple ring

::: theorem thm:weya-simple (The Weyl algebra is a simple domain) {lean="none: Mathlib has no Weyl algebra by generators and relations"}
Let $k$ be a field and $n \geq 1$.

1. For every characteristic of $k$, the ring $A_n(k)$ is a domain: if $P \neq 0$ and $Q \neq 0$, then $PQ \neq 0$.
2. If $k$ has characteristic $0$, then $A_n(k)$ is a simple ring: its only two-sided ideals are $0$ and $A_n(k)$.
:::

::: proof
(1) Give $A_n(k)$ the order filtration. By @prop:weya-graded its associated graded ring is the polynomial ring $k[x_1, \dots, x_n, \xi_1, \dots, \xi_n]$, which is an [[integral-domain|integral domain]] (@prop:pring-several-domain). Let $P$ and $Q$ be nonzero. Their symbols are nonzero, so $\sigma(P) \sigma(Q) \neq 0$. By @lem:weya-symbol-product, $PQ \neq 0$.

(2) Let $I$ be a two-sided ideal with an element $P \neq 0$. For $u \in I$ and every $v$, both $uv$ and $vu$ lie in $I$, so $[u, v] \in I$. We use @lem:weya-brackets to lower $P$ to a nonzero constant inside $I$.

Write $P = \sum c_{ab}\, x^a \partial^b$, and let $m$ be the largest $\lvert b \rvert$ with $c_{ab} \neq 0$. If $m > 0$, choose a term with $c_{ab} \neq 0$ and $\lvert b \rvert = m$, and choose $i$ with $b_i > 0$. By @lem:weya-brackets, $[P, x_i] = \sum c_{ab}\, b_i\, x^a \partial^{b - e_i}$. The terms with $b_i = 0$ drop out. The other terms keep distinct exponents, and their coefficients $c_{ab} b_i$ are not $0$ for the chosen term, because $b_i$ is a positive integer and $k$ has characteristic $0$. So $[P, x_i]$ is a nonzero element of $I$, and its largest $\lvert b \rvert$ is $m - 1$. After $m$ such steps we have a nonzero element $f(x)$ of $I$ with no letter $\partial$.

Now let $d$ be the largest $\lvert a \rvert$ among the terms of $f$. If $d > 0$, choose $i$ such that $x_i$ occurs in a term of degree $d$. Then $[\partial_i, f] = \frac{\partial f}{\partial x_i}$ is a nonzero element of $I$, with largest degree $d - 1$, for the same reason. After $d$ steps we reach a nonzero constant $c \in I$. Then $1 = c^{-1} c \in I$, so $I = A_n(k)$.
:::

The domain property gives cancellation: if $PQ = PQ'$ and $P \neq 0$, then $P(Q - Q') = 0$, so $Q = Q'$. Simplicity gives a fact that @sec:weya-dixmier uses. Let $\varphi$ be a ring homomorphism from $A_n(k)$, with $k$ of characteristic $0$, to a nonzero ring. Its kernel is a two-sided ideal that does not contain $1$, so the kernel is $0$, and $\varphi$ is injective.

::: example ex:weya-descent (A descent to a constant)
Let $k$ have characteristic $0$, and let $I$ be a two-sided ideal of $A_1(k)$ that contains $P = x + x^2 \partial$. Three brackets give

$$
[\partial, x + x^2 \partial] = 1 + 2x\partial, \qquad [\partial, 1 + 2x\partial] = 2\partial, \qquad [2\partial, x] = 2 .
$$

So $2 \in I$, and $I = A_1(k)$. @fig:weya-simple draws the path on the grid of monomials. In characteristic $2$ the first bracket already gives $1$. But there every bracket of $x^2$ with a generator is $0$, since $[\partial, x^2] = 2x$, so for $x^2$ the descent cannot start.
:::

::: figure fig:weya-simple {fig=a18-weya-simple width=0.7}
The descent of @ex:weya-descent on the grid of monomials $x^a \partial^b$ of $A_1(k)$. A bracket with $\partial$ moves each point one step to the left, and a bracket with $x$ moves it one step down. The path ends at the origin, the constant $2$.
:::

## The center

The center $Z(R)$ of a ring $R$ is the set of elements that commute with all elements of $R$. An element commutes with every element of $A_n(k)$ if and only if it commutes with the $2n$ generators. So $P \in Z(A_n)$ if and only if $[\partial_i, P] = 0$ and $[P, x_i] = 0$ for all $i$.

::: proposition prop:weya-centre (The center of the Weyl algebra) {lean="none: Mathlib has Subring.center but no Weyl algebra to apply it to"}
Let $k$ be a field.

1. If $k$ has characteristic $0$, then $Z(A_n(k)) = k$.
2. If $k$ has characteristic $p > 0$, then $Z(A_n(k))$ is the subalgebra $k[x_1^p, \dots, x_n^p, \partial_1^p, \dots, \partial_n^p]$. It is a polynomial ring in these $2n$ elements. Also $A_n(k)$ is a free module over $Z(A_n(k))$, with the basis of the $p^{2n}$ monomials $x^r \partial^s$ with $0 \leq r_i, s_i < p$ for all $i$.
:::

::: proof
Let $P = \sum c_{ab}\, x^a \partial^b$. By @lem:weya-brackets and @prop:weya-basis, $[\partial_i, P] = 0$ if and only if $c_{ab}\, a_i = 0$ in $k$ for all $a, b$, and $[P, x_i] = 0$ if and only if $c_{ab}\, b_i = 0$ for all $a, b$.

(1) In characteristic $0$ the integer $a_i$ is $0$ in $k$ only when $a_i = 0$. So $P$ is central if and only if $c_{ab} = 0$ for all $(a, b) \neq (0, 0)$, that is, $P \in k$.

(2) In characteristic $p$, the integer $a_i$ is $0$ in $k$ exactly when $p$ divides $a_i$. So $P$ is central if and only if every term with $c_{ab} \neq 0$ has all $a_i$ and all $b_i$ divisible by $p$. Hence $Z = Z(A_n(k))$ is the span of the monomials $x^{pa} \partial^{pb}$. The elements $x_i^p$ and $\partial_i^p$ are central, so they commute with each other, and $x^{pa} \partial^{pb}$ is the product $\prod_i (x_i^p)^{a_i} \prod_i (\partial_i^p)^{b_i}$. Therefore $Z$ is the subalgebra that these $2n$ elements generate. The monomials in them are distinct basis vectors of $A_n(k)$, so they are independent, and $Z$ is a polynomial ring in $2n$ variables.

For the basis over $Z$, write each exponent as $a = pa' + r$ and $b = pb' + s$ with $0 \leq r_i, s_i < p$. Because $\partial^{pb'}$ is central,

$$
x^a \partial^b = x^{pa'} x^r \partial^{pb'} \partial^s = \bigl( x^{pa'} \partial^{pb'} \bigr)\, x^r \partial^s .
$$

Division with remainder makes the pair $((a', b'), (r, s))$ unique. So the products of a monomial of $Z$ with one of the $p^{2n}$ elements $x^r \partial^s$ run once over the basis of @prop:weya-basis. Hence every element of $A_n(k)$ is a unique combination $\sum z_{rs}\, x^r \partial^s$ with $z_{rs} \in Z$.
:::

In characteristic $p$, then, the ring $A_n(k)$ is not simple. The element $x_1^p$ is central, so $A_n x_1^p$ is a two-sided ideal, and @exr:weya-xp-ideal shows that it is proper. The descent of the proof fails at the same place: the bracket $[\partial, x^p] = p x^{p-1}$ is $0$. The center also explains @prop:weya-operators: $\partial^p$ is central and $\theta(\partial^p) = 0$. The program `examples/A18/weyl` checks that $x^p$ and $\partial^p$ are central for $p = 2, 3, 5, 7$.

::: check chk:weya-simple
1. Let $k$ have characteristic $0$. Lower $x \partial^2$ to a nonzero constant by brackets with $x$ and $\partial$.
2. Is $x^2$ central in $A_1(k)$ when $k$ has characteristic $2$? Is $x^2$ central when $k = \mathbb{Q}$?
3. Which step of the proof of @thm:weya-simple (1) does not depend on the characteristic, and why?
4. What is the rank of $A_2(k)$ over its center when $k$ has characteristic $3$?
:::
