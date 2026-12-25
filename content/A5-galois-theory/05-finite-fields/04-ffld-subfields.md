---
title: Subfields
---

The fields $\mathbb{F}_4$ and $\mathbb{F}_8$ both contain $\mathbb{F}_2$. Does $\mathbb{F}_{16}$ contain $\mathbb{F}_4$? Does it contain $\mathbb{F}_8$? The degrees decide, and the answer is as simple as it could be.

## The subfields of a finite field

::: theorem thm:ffld-subfields (The subfields of a finite field)
Let $p$ be a prime and $n \geq 1$.

1. If $E$ is a subfield of $\mathbb{F}_{p^n}$, then $E$ has $p^m$ elements for some $m$ that divides $n$.
2. For each $m$ that divides $n$, the field $\mathbb{F}_{p^n}$ has exactly one subfield with $p^m$ elements, namely
$$ \{a \in \mathbb{F}_{p^n} : a^{p^m} = a\} . $$
:::

::: proof
1. $E$ contains the prime field $\mathbb{F}_p$, and $E$ is finite, so $E$ has $p^m$ elements with $m = [E : \mathbb{F}_p]$. By the tower law, $n = [\mathbb{F}_{p^n} : E] \cdot m$, so $m$ divides $n$ (@cor:fext-degree-divides).
2. Let $m$ divide $n$, say $n = mk$. Then $p^m - 1$ divides $p^n - 1 = (p^m)^k - 1$, with quotient $s = 1 + p^m + \dots + p^{m(k-1)}$. By the identity $y^s - 1 = (y - 1)(1 + y + \dots + y^{s-1})$ with $y = x^{p^m - 1}$, the polynomial $x^{p^m - 1} - 1$ divides $x^{(p^m - 1)s} - 1 = x^{p^n - 1} - 1$. So $x^{p^m} - x$ divides $x^{p^n} - x$.

By @prop:ffld-roots-xq, $x^{p^n} - x$ splits over $\mathbb{F}_{p^n}$ with distinct roots. So its factor $x^{p^m} - x$ has $p^m$ distinct roots in $\mathbb{F}_{p^n}$. As in the proof of @thm:ffld-existence, these roots form a subfield $E$ with $p^m$ elements.

For uniqueness, let $E'$ be any subfield with $p^m$ elements. By @prop:ffld-roots-xq applied to $E'$, every element of $E'$ is a root of $x^{p^m} - x$, so $E' \subseteq E$. Both have $p^m$ elements, so $E' = E$.
:::

::: lean thm:ffld-subfields
:::

So $\mathbb{F}_{16}$ contains $\mathbb{F}_2$ and $\mathbb{F}_4$, and not $\mathbb{F}_8$, since 3 does not divide 4. In @ex:ffld-f16 the subfield $\mathbb{F}_4$ is the set of solutions of $a^4 = a$: these are $0$ and the elements of order dividing 3, namely $1$, $\alpha^5 = \alpha^2 + \alpha$ and $\alpha^{10} = \alpha^2 + \alpha + 1$. You can check that $\alpha^5$ is a root of $x^2 + x + 1$, as an element of $\mathbb{F}_4 \setminus \mathbb{F}_2$ must be.

In the cyclic group $\mathbb{F}_{p^n}^\times$ of order $p^n - 1$, the subfield $\mathbb{F}_{p^m}$ gives the unique subgroup of order $p^m - 1$. If $\alpha$ generates $\mathbb{F}_{p^n}^\times$, then $\alpha^{(p^n - 1)/(p^m - 1)}$ generates $\mathbb{F}_{p^m}^\times$. For $\mathbb{F}_4 \subset \mathbb{F}_{16}$ the exponent is $15/3 = 5$.

## Two lattices with the same shape

The theorem matches the subfields of $\mathbb{F}_{p^n}$ with the divisors of $n$. The match respects inclusion: $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^{m'}}$ inside $\mathbb{F}_{p^n}$ exactly when $m$ divides $m'$. So the lattice of subfields has the shape of the lattice of divisors of $n$ (@fig:ffld-lattices).

::: figure fig:ffld-lattices {fig=a5-ffld-lattices width=0.95}
Left: the six subfields of $\mathbb{F}_{2^{12}}$, from $\mathbb{F}_2$ at the bottom to $\mathbb{F}_{4096}$ at the top, with a line when one field contains the other with no field between. Right: the divisors 1, 2, 3, 4, 6, 12 of 12, with a line for each divisibility with no divisor between. The two diagrams have the same shape.
:::

In the lattice, the intersection of $\mathbb{F}_{p^a}$ and $\mathbb{F}_{p^b}$ inside $\mathbb{F}_{p^n}$ is $\mathbb{F}_{p^{\gcd(a, b)}}$, and the smallest subfield that contains both is $\mathbb{F}_{p^{\operatorname{lcm}(a, b)}}$. Thus $\mathbb{F}_{16} \cap \mathbb{F}_{64} = \mathbb{F}_4$ inside $\mathbb{F}_{2^{12}}$, and the compositum of $\mathbb{F}_8$ and $\mathbb{F}_{16}$ is all of $\mathbb{F}_{2^{12}}$.

Chapter 6 will draw a second picture beside the subfields: the subgroups of the automorphism group. For $\mathbb{F}_{p^n}$ that group is cyclic of order $n$ (@sec:ffld-frobenius), and the subgroups of a cyclic group of order $n$ also match the divisors of $n$, but upside down.

## Fixed points of a power of a map

The subfield $\mathbb{F}_{p^m}$ is the set of points fixed by the map $a \mapsto a^{p^m}$. The set of fixed points makes sense for every $m$, not only the divisors of $n$.

::: example ex:ffld-fixed-points (Fixed points of a ↦ a^(2^m) in the field with 4096 elements)
In $\mathbb{F}_{2^{12}}$, the solutions of $a^{2^5} = a$ are the roots of $x^{32} - x$ that lie in the field. They are the fixed points of the homomorphism $\operatorname{Fr}^5$, so they form a subfield $E$. Both $\operatorname{Fr}^5$ and $\operatorname{Fr}^{12}$ are the identity on $E$, and $1 = 5 \cdot 5 - 2 \cdot 12$. So $\operatorname{Fr} = (\operatorname{Fr}^5)^5 \circ (\operatorname{Fr}^{12})^{-2}$ is the identity on $E$ too. Hence $E = \mathbb{F}_2$, and only $0$ and $1$ satisfy $a^{32} = a$. In general the solutions of $a^{2^m} = a$ in $\mathbb{F}_{2^{12}}$ form $\mathbb{F}_{2^{\gcd(m, 12)}}$. The package `gf` counts them for $m = 1, 2, 3, 4, 5, 6, 8$ and $12$.
:::

::: check chk:ffld-subfields
1. List the subfields of $\mathbb{F}_{3^{6}}$ and draw their lattice.
2. Inside $\mathbb{F}_{2^{12}}$, what are $\mathbb{F}_8 \cap \mathbb{F}_{64}$ and the compositum of $\mathbb{F}_4$ and $\mathbb{F}_8$?
3. In $\mathbb{F}_{16}$ of @ex:ffld-f16, show that $\alpha^{10}$ is the other root of $x^2 + x + 1$.
:::
