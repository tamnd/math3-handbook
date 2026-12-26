---
title: Lagrange's theorem
---

The cosets of a subgroup $H$ cut a finite group into pieces of the same size $|H|$, like a wall built from equal bricks (@fig:cos-lagrange-bricks). Counting the bricks gives the first theorem of group theory with real strength. It says which orders a subgroup can have, and it proves the theorems of Fermat and Euler of F1 in a few lines.

::: figure fig:cos-lagrange-bricks {fig=a3-cos-lagrange-bricks width=0.9}
The group $\mathbb{Z}/12$ as a wall of cosets. For $H = \langle 4 \rangle$ there are four rows of three; for $H = \langle 3 \rangle$ there are three rows of four. In both cases $12 = [G : H] \cdot |H|$.
:::

::: theorem thm:cos-lagrange (Lagrange's theorem)
Let $G$ be a finite group and $H$ a subgroup of $G$. Then
$$ |G| = [G : H] \cdot |H| . $$ {#eq:cos-lagrange}
In particular the order of $H$ and the index of $H$ both divide the order of $G$.
:::

::: proof
By @prop:cos-cosets-partition the left cosets of $H$ partition $G$, and there are $[G : H]$ of them. By @prop:cos-coset-size each has $|H|$ elements. Adding the sizes of the parts gives $|G| = [G : H] \cdot |H|$.
:::

::: lean thm:cos-lagrange
:::

So a group of order 12 has no subgroup of order 5, 7, 8, 9, 10 or 11. In $D_4$ the subgroups of @fig:cos-opening have orders 1, 2, 4 and 8, all divisors of 8. The theorem does not say that a subgroup of each divisor exists; @sec:cos-converse shows that it may not.

## Orders of elements

::: corollary cor:cos-order-divides (The order of an element divides the order of the group)
Let $G$ be a finite group and $g \in G$. Then $\operatorname{ord}(g)$ divides $|G|$, and $g^{|G|} = e$.
:::

::: proof
By @prop:cos-cyclic-order the subgroup $\langle g \rangle$ has $\operatorname{ord}(g)$ elements, and by @thm:cos-lagrange this number divides $|G|$. Write $|G| = m \operatorname{ord}(g)$. Then $g^{|G|} = (g^{\operatorname{ord}(g)})^m = e$.
:::

::: lean cor:cos-order-divides
:::

::: example ex:cos-orders-s4 (Orders in $S_4$)
The 24 elements of $S_4$ have the orders 1 (one element), 2 (nine), 3 (eight) and 4 (six), as @exr:grp-closure-compute finds. All divide 24. No element has order 6, 8, 12 or 24, although these orders also divide 24. So $S_4$ is not cyclic, and the corollary gives a condition that is necessary, not sufficient.
:::

::: corollary cor:cos-prime-order (Groups of prime order)
A group $G$ of prime order $p$ is cyclic, and each element other than $e$ generates it. So $G \cong \mathbb{Z}/p$.
:::

::: proof
Let $g \neq e$. The order of $\langle g \rangle$ divides $p$ and is not 1, so it is $p$, and $\langle g \rangle = G$. A cyclic group of order $p$ is isomorphic to $\mathbb{Z}/p$ by @sec:cos-cyclic.
:::

::: lean cor:cos-prime-order
:::

So there is one group of order 2, one of order 3, one of order 5 and one of order 7, up to isomorphism. With the two groups of order 4 and the two of order 6 found by Cayley (@exr:grp-cayley-1854), this lists the groups of order less than 8. Chapter 12 goes on to order 15.

## Fermat and Euler

The units modulo $n$ form the group $U(n)$ of order $\varphi(n)$. Lagrange's theorem in this group is Euler's theorem of F1 (@prop:euler-theorem).

::: corollary cor:cos-euler (Euler's theorem)
If $\gcd(a, n) = 1$, then $a^{\varphi(n)} \equiv 1 \pmod{n}$. In particular, if $p$ is a prime that does not divide $a$, then $a^{p-1} \equiv 1 \pmod{p}$.
:::

::: proof
The class of $a$ lies in $U(n)$, a group of order $\varphi(n)$. By @cor:cos-order-divides its power $\varphi(n)$ is the identity class $1$. For a prime $p$, $\varphi(p) = p - 1$, which gives Fermat's little theorem (@thm:fermat-little).
:::

::: lean cor:cos-euler
:::

F1 proved these theorems by multiplying out a product of all units in two ways. The group proof hides that computation inside the partition into cosets. The order of $a$ modulo $n$, the least $k \ge 1$ with $a^k \equiv 1$, divides $\varphi(n)$. For example $2$ has order $10$ modulo $11$, a divisor of $\varphi(11) = 10$, and $3$ has order $5$, since $3^5 = 243 = 22 \cdot 11 + 1$.

::: check chk:cos-lagrange
1. Can a group of order 20 have an element of order 8? A subgroup of order 10?
2. Use @cor:cos-euler to find $7^{100}$ modulo 15.
3. A group has order 35, and $g^5 \neq e$ and $g^7 \neq e$. What is the order of $g$?
:::
