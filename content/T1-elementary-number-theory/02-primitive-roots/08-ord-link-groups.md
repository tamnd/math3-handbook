---
title: "Link: cyclic groups"
---

This section restates the chapter in the language of groups, for the readers of A3. The later chapters do not depend on it.

## Primitive roots and cyclic groups {#sec:ord-cyclic link=A3}

In the [[group-of-units|group of units]] $(\mathbb{Z}/n\mathbb{Z})^{\times}$, the order $\operatorname{ord}_n(a)$ of @def:ord-order is the [[order-of-element|order of the element]] $a$, and @prop:ord-divides is a fact about every [[group]]: $a^m = e$ exactly when the order of $a$ divides $m$. A group is cyclic when one element, a generator, has all elements as its powers. So a primitive root modulo $n$ is a generator of $(\mathbb{Z}/n\mathbb{Z})^{\times}$, and @thm:ord-which-n says:

> The group $(\mathbb{Z}/n\mathbb{Z})^{\times}$ is cyclic exactly when $n$ is 2, 4, $p^k$ or $2p^k$ for an odd prime $p$.

Several results of the chapter are cases of facts about groups.

- @prop:ord-order-of-power holds in every group: if $a$ has order $d$, then $a^k$ has order $d/\gcd(k, d)$. So a cyclic group of [[group-order|order]] $m$ has exactly $\varphi(d)$ elements of order $d$ for each divisor $d$ of $m$, and @thm:ord-sum-phi counts its elements by their orders.
- The proof of @prop:ord-count-of-order-d used only two facts: the group is finite and abelian, and $x^d = 1$ has at most $d$ solutions in it. The same proof shows that every finite subgroup of the nonzero elements of a field is cyclic. This is how algebra books prove @thm:ord-primitive-p.
- When $g$ is a primitive root, the index $\operatorname{ind}_g$ is a [[group-isomorphism|group isomorphism]] from $(\mathbb{Z}/n\mathbb{Z})^{\times}$ with multiplication onto $\mathbb{Z}/\varphi(n)\mathbb{Z}$ with addition. This is the content of @prop:ord-index-rules. Every cyclic group of order $m$ is isomorphic to $\mathbb{Z}/m\mathbb{Z}$ in this way.
- By @prop:ord-two-power, each unit modulo $2^k$ is $\pm 5^j$ in exactly one way, for $k \geq 3$. So $(\mathbb{Z}/2^k\mathbb{Z})^{\times}$ is isomorphic to the product of a cyclic group of order 2 and a cyclic group of order $2^{k-2}$. With the Chinese remainder theorem, $(\mathbb{Z}/n\mathbb{Z})^{\times}$ is a product of cyclic groups for every $n$.
- Carmichael's function $\lambda_C(n)$ is the exponent of the group: the least $e$ with $a^e = 1$ for all elements. For a finite abelian group, part 3 of @prop:ord-carmichael-formula holds in general, and some element has an order equal to the exponent. The group is cyclic exactly when its exponent equals its order.

The units modulo a prime $p$ also behave like the complex roots of unity. The $p - 1$ units are the roots of $x^{p-1} - 1$ modulo $p$, as the $m$ complex numbers $e^{2\pi i k/m}$ are the roots of $x^m - 1$. A primitive root modulo $p$ plays the part of a primitive $(p - 1)$-th root of unity, whose powers give all the others.
