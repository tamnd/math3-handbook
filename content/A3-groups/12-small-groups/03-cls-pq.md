---
title: Orders 2p and pq
---

Take a group $G$ of order 6. By Cauchy's theorem it has an element $r$ of order 3 and an element $s$ of order 2. The subgroup $\langle r \rangle$ has index 2, so it is normal, and $s r s^{-1}$ is $r$ or $r^2$. If $s r s^{-1} = r$, then $r$ and $s$ commute, and $rs$ has order 6, so $G$ is cyclic. If $s r s^{-1} = r^2 = r^{-1}$, then $r$ and $s$ satisfy the relations of $D_3$, the symmetries of a triangle. So there are two groups of order 6. This section does the same for every order $2p$, and then for every product $pq$ of two primes.

## Orders 2p

::: proposition prop:cls-2p (Groups of order 2p)
Let $p$ be an odd prime. Every group of order $2p$ is isomorphic to exactly one of $\mathbb{Z}/2p$ and the dihedral group $D_p$.
:::

::: proof
Let $|G| = 2p$. By @thm:act-cauchy, $G$ has an element $r$ of order $p$ and an element $s$ of order 2. Let $N = \langle r \rangle$. It has index 2, so it is normal (@prop:hom-index-two), and $s \notin N$, since the elements of $N$ other than $e$ have order $p$. So $G = N \cup N s$, and every element is $r^i$ or $r^i s$ with $0 \leq i < p$.

As $N$ is normal, $s r s^{-1} = r^k$ for some $k$. Conjugation by $s$ twice is conjugation by $s^2 = e$, so $r = s^2 r s^{-2} = r^{k^2}$, and $p$ divides $k^2 - 1 = (k - 1)(k + 1)$. As $p$ is prime, $k \equiv 1$ or $k \equiv -1 \pmod p$.

If $k \equiv 1$, then $s r = r s$, so $G$ is abelian. The element $rs$ has $(rs)^j = r^j s^j$, which is $e$ only when $p \mid j$ and $2 \mid j$. So $rs$ has order $2p$, and $G \cong \mathbb{Z}/2p$.

If $k \equiv -1$, then $s r s^{-1} = r^{-1}$, so $(sr)^2 = (s r s^{-1}) r = e$, using $s^{-1} = s$. So $r$ and $s$ satisfy the relators of $\langle r, s \mid r^p, s^2, (sr)^2 \rangle$, which is a presentation of $D_p$ (@prop:pres-dihedral). By von Dyck's theorem (@thm:pres-dyck) there is a homomorphism from $D_p$ to $G$ that sends the generators to $r$ and $s$. It is onto, since $r$ and $s$ generate $G$, and both groups have $2p$ elements, so it is an isomorphism.

The two groups are not isomorphic, since $\mathbb{Z}/2p$ is abelian and $D_p$ is not.
:::

The proof gives more than the list. It shows that a group of order $2p$ is determined by one number, the $k$ with $s r s^{-1} = r^k$, and that $k$ must be a square root of 1 modulo $p$. The two square roots $1$ and $-1$ give the two groups. Up to order 15 this covers $6 = 2 \cdot 3$, $10 = 2 \cdot 5$ and $14 = 2 \cdot 7$. Their profiles are

| group | profile | group | profile |
| --- | --- | --- | --- |
| $\mathbb{Z}/6$ | $1{:}1 \ 2{:}1 \ 3{:}2 \ 6{:}2$ | $D_3$ | $1{:}1 \ 2{:}3 \ 3{:}2$ |
| $\mathbb{Z}/10$ | $1{:}1 \ 2{:}1 \ 5{:}4 \ 10{:}4$ | $D_5$ | $1{:}1 \ 2{:}5 \ 5{:}4$ |
| $\mathbb{Z}/14$ | $1{:}1 \ 2{:}1 \ 7{:}6 \ 14{:}6$ | $D_7$ | $1{:}1 \ 2{:}7 \ 7{:}6$ |

and $D_3 \cong S_3$, since $S_3$ is a group of order 6 that is not abelian.

## Orders pq

For two odd primes the same idea works with semidirect products. Chapters 5 and 7 did the work.

::: theorem thm:cls-pq (Groups of order pq)
Let $p < q$ be primes.

1. If $p \nmid q - 1$, every group of order $pq$ is cyclic.
2. If $p \mid q - 1$, there are exactly two groups of order $pq$ up to isomorphism: $\mathbb{Z}/pq$, and $\mathbb{Z}/q \rtimes_\varphi \mathbb{Z}/p$ with $\varphi_1(x) = bx$, where $b$ is any element of order $p$ in $U(q)$. The second is not abelian.
:::

::: proof
Part 1 is @prop:syl-order-pq-cyclic, and part 2 is @prop:sdp-order-pq.
:::

::: lean thm:cls-pq
:::

The case $p = 2$ is @prop:cls-2p, since the element of order 2 in $U(q)$ is $-1$. The element $b$ in part 2 acts on $\mathbb{Z}/q$ by multiplication, and @fig:cls-order-pq draws this action for $q = 7$. Multiplication by $2$ moves the six elements $x \neq 0$ in two cycles of length 3, since $2^3 = 8 = 1$ in $U(7)$. It builds the group of order 21. Multiplication by $-1$ swaps $x$ and $-x$, a reflection of the 7 points, and it builds $D_7$.

::: figure fig:cls-order-pq {fig=a3-cls-order-pq width=0.9}
Two automorphisms of $\mathbb{Z}/7$, drawn on its seven elements. (a) $x \mapsto 2x$ has order 3 in $U(7)$, with the cycles $(1\ 2\ 4)$ and $(3\ 6\ 5)$; it gives $\mathbb{Z}/7 \rtimes \mathbb{Z}/3$, of order 21. (b) $x \mapsto -x$ has order 2, with the cycles $(1\ 6)$, $(2\ 5)$ and $(3\ 4)$; it gives $D_7$.
:::

In the range of this chapter, the only order $pq$ with two odd primes is $15 = 3 \cdot 5$. Here $3 \nmid 4$, so every group of order 15 is cyclic, with profile $1{:}1 \ 3{:}2 \ 5{:}4 \ 15{:}8$. The first odd order with a group that is not abelian is $21 = 3 \cdot 7$, since $3 \mid 6$.

::: check chk:cls-pq
1. Which of the orders 15, 21, 33, 35, 39 and 55 have a group that is not abelian?
2. In $D_5$, let $r$ be a turn of order 5 and $s$ a reflection. Find the $k$ with $s r s^{-1} = r^k$.
3. Find the elements of order 2 in $U(11)$ and of order 5 in $U(11)$.
:::
