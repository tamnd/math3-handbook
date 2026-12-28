---
title: Which groups are complements
---

In a Frobenius group each element $h \ne 1$ of the complement $H$ moves all elements of $N \setminus \{1\}$. How much does this say about $H$? Cyclic groups occur in @ex:frbg-affine, and $Q_8$ occurs in Section 6.1. This section shows that a product such as $\mathbb{Z}/3 \times \mathbb{Z}/3$ never occurs, and neither does $S_3$.

## A sum over a partition

The tool is a simple count. Suppose that a group $U$ is a union of at least two subgroups $U_1, \dots, U_k$ other than 1, and that different ones meet only in 1. We call this a partition of $U$. For example, $S_3$ has a partition into $A_3$ and three subgroups of order 2.

::: lemma lem:frbg-partition-sum (Sum over a partition) {lean="none: not in Mathlib"}
Let a finite group $U$ have a partition into $k$ subgroups $U_1, \dots, U_k$, with $k \ge 2$. Let $U$ act by automorphisms on an abelian group $V$, written additively. Suppose that for each $i$ the element 0 is the only element of $V$ that is fixed by all of $U_i$. Then $(k - 1)v = 0$ for all $v \in V$.
:::

::: proof
Let $v \in V$. The sum $\sum_{u \in U_i} uv$ is fixed by $U_i$, so it is 0. Add these equations for all $i$. In the total each $u \ne 1$ occurs once, and 1 occurs $k$ times. So
$$
0 = \sum_{i=1}^{k} \sum_{u \in U_i} uv = \sum_{u \in U} uv + (k - 1)v .
$$
The sum over $U$ is fixed by $U$. In particular $U_1$ fixes it, so it is 0. Hence $(k - 1)v = 0$.
:::

## The Sylow subgroups

::: theorem thm:frbg-complement-sylow (Sylow subgroups of a Frobenius complement) {lean="none: Frobenius groups are not in Mathlib"}
Let $H$ be a Frobenius complement in a finite group $G$.

1. Let $p$ and $q$ be primes, which may be equal. Every subgroup of $H$ of order $pq$ is cyclic.
2. A Sylow $p$-subgroup of $H$ is cyclic if $p$ is odd. For $p = 2$ it is cyclic or a generalized quaternion group.
3. If $|H|$ is odd, then $H$ is metacyclic. It has the form given in @thm:tnsf-metacyclic.
:::

::: proof
*Part 1.* Let $U \le H$ have order $pq$ and suppose that $U$ is not cyclic. We first find an abelian group on which $U$ acts. Then we use @lem:frbg-partition-sum.

Let $r$ be a prime divisor of $|N|$. The group $U$ acts on $N$ by conjugation, and $|U|$ is prime to $|N|$. A group of order $pq$ is solvable. So we may use @thm:schz-coprime-action, and there is a Sylow $r$-subgroup $R$ of $N$ with $uRu^{-1} = R$ for all $u \in U$. The set
$$
V = \{z \in Z(R) : z^r = 1\}
$$
is an abelian group. It is not trivial by @prop:act-p-group-center. It is characteristic in $R$, so $U$ acts on it. No element $u \ne 1$ of $U$ fixes an element of $V$ other than 1.

Next we find a partition of $U$. All elements $u \ne 1$ of $U$ have prime order, because an element of order $pq$ would generate $U$, and for $p = q$ an element of order $p^2$ would do so. So $U$ is the union of its subgroups of prime order, and different ones meet in 1. How many are there? If $p = q$, there are $(p^2 - 1)/(p - 1) = p + 1$. If $p < q$, there is one subgroup of order $q$, by the Sylow theorems. The other $pq - q = q(p - 1)$ elements have order $p$, and they lie in $q$ subgroups. This makes $q + 1$ subgroups.

By @lem:frbg-partition-sum we get $qv = 0$ for all $v \in V$, written additively, in both cases. But $rv = 0$ too, and $r \ne q$, since $r$ divides $|N|$ and $q$ divides $|H|$. So $V = 0$, a contradiction.

*Part 2.* Let $P \ne 1$ be a Sylow $p$-subgroup of $H$. Let $z \in Z(P)$ have order $p$. If $P$ had a second subgroup $\langle y \rangle$ of order $p$, then $\langle y, z \rangle$ would be a group of order $p^2$ that is not cyclic, against Part 1. So $P$ has exactly one subgroup of order $p$. By @thm:pgrp-unique-subgroup it is cyclic, or $p = 2$ and it is a generalized quaternion group.

*Part 3.* If $|H|$ is odd, all Sylow subgroups of $H$ are cyclic by Part 2, and @thm:tnsf-metacyclic applies.
:::

The condition on the subgroups of order $pq$ is easy to verify, and it excludes many groups. A complement contains no $S_3$, no $V_4$ and no $A_4$. It has at most one element of order 2, as the next proposition shows.

A complement of odd order need not be cyclic, although all its subgroups of order $pq$ are.

::: example ex:frbg-order-63 (A complement of order 63)
Over the field $\mathbb{F}_{43}$ take the matrices
$$
x = \begin{pmatrix} 4 & 0 & 0 \\ 0 & 16 & 0 \\ 0 & 0 & 41 \end{pmatrix}, \qquad y = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 6 & 0 & 0 \end{pmatrix} .
$$
The number 4 has order 7 modulo 43, and $16 = 4^2$, $41 = 4^4$. So $x$ has order 7. The matrix $y^3$ is the scalar 6, which has order 3, so $y$ has order 9. A short calculation gives $yxy^{-1} = x^2$. So $x$ and $y$ generate a group $H$ of order 63 that is not abelian.

An element $h \ne 1$ of $H$ has a power of order 7 or 3. The group $\langle x \rangle$ is a normal Sylow 7-subgroup, so the elements of order 7 are the powers $x^k \ne 1$. The scalar $y^3$ is central, so it lies in each Sylow 3-subgroup. These groups are cyclic, and so the only elements of order 3 are $y^3$ and $y^{-3}$. None of the diagonal matrices $x^k$ and $y^{\pm 3}$ has the eigenvalue 1. So $h$ fixes only the vector 0. Hence $\mathbb{F}_{43}^3 \rtimes H$ is a Frobenius group, and its complement is not cyclic.
:::

## Complements of even order

::: proposition prop:frbg-even (Complements of even order) {lean="none: Mathlib has the main step as MonoidHom.FixedPointFree.commute_all_of_involutive"}
Let $G$ be a Frobenius group with the kernel $N$ and a complement $H$ of even order. Then $H$ has exactly one element $t$ of order 2, and $t \in Z(H)$. We have $tnt^{-1} = n^{-1}$ for all $n \in N$, and $N$ is abelian.
:::

::: proof
Let $t \in H$ have order 2. Consider the map $f : N \to N$ with $f(n) = n^{-1} \cdot tnt^{-1}$. Suppose that $f(n) = f(m)$. Then $mn^{-1} = tmt^{-1} \cdot (tnt^{-1})^{-1} = t(mn^{-1})t^{-1}$. So $mn^{-1}$ commutes with $t$, and $m = n$. Hence $f$ is injective, and it is bijective because $N$ is finite.

Now let $x \in N$. Write $x = n^{-1}tnt^{-1}$. Since $t^2 = 1$, we get $txt^{-1} = tn^{-1}t^{-1} \cdot n = (n^{-1}tnt^{-1})^{-1} = x^{-1}$. So $t$ inverts each element of $N$. The map $x \mapsto x^{-1}$ is then an automorphism of $N$. It follows that $xy = (y^{-1}x^{-1})^{-1} = yx$ for $x, y \in N$, and $N$ is abelian.

Let $t'$ be another element of $H$ of order 2. It inverts $N$ too. So $t't$ commutes with all elements of $N$, and $N \ne 1$. Therefore $t't = 1$ and $t' = t$. For $h \in H$ the element $hth^{-1}$ has order 2, so it is equal to $t$. Hence $t \in Z(H)$.
:::

So a kernel that is not abelian has a complement of odd order, and by @thm:frbg-complement-sylow this complement is metacyclic.

## A complement that is not solvable

::: example ex:frbg-sl25 (The group SL2(5) as a complement)
Let $p$ be a prime, and let $K$ be a subgroup of $\mathrm{SL}_2(p)$ whose order is prime to $p$. Suppose that $g \in K$ fixes a vector $v \ne 0$. Then 1 is an eigenvalue of $g$. The determinant is 1, so both eigenvalues are 1, and $(g - 1)^2 = 0$. It follows that $g^p = 1 + (g - 1)^p = 1$. The order of $g$ is prime to $p$, so $g = 1$. Hence $\mathbb{F}_p^2 \rtimes K$ is a Frobenius group if $K \ne 1$.

Now let $p = 11$ and
$$
S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad T = \begin{pmatrix} 3 & 1 \\ 0 & 4 \end{pmatrix} .
$$
A program shows that $S$ and $T$ generate a subgroup $K$ of $\mathrm{SL}_2(11)$ of order 120. There is an isomorphism from $\mathrm{SL}_2(5)$ to $K$ that sends the matrices $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ over $\mathbb{F}_5$ to $S$ and $T$. Since 120 is prime to 11, the group $\mathrm{SL}_2(5)$ is a Frobenius complement. The Frobenius group $\mathbb{F}_{11}^2 \rtimes K$ has order $121 \cdot 120 = 14520$. It is not solvable, because $\mathrm{SL}_2(5)$ has the quotient $A_5$ (@prop:tnsf-a5-cover). Also $K$ is transitive on the $120$ vectors other than 0, because each orbit has 120 elements. Section 6.7 comes back to this.
:::

@fig:frbg-complement shows the subgroups of $\mathrm{SL}_2(5)$. All of them other than 1 are Frobenius complements, because a subgroup $U \ne 1$ of a complement acts without fixed points too.

::: figure fig:frbg-complement {fig=a15-frbg-complement width=0.9}
The twelve conjugacy classes of subgroups of $\mathrm{SL}_2(5)$, with their orders. A line goes from a class to the next larger ones. The groups in round frames are cyclic, and the groups in boxes are not abelian. The Sylow subgroups have the orders 8, 3 and 5. The group of order 4 is cyclic, so $V_4$ does not occur.
:::

How far is $\mathrm{SL}_2(5)$ typical? Zassenhaus gave the answer in 1935 [@zassenhaus1935]. The notes say more about his proof. We state the result and do not prove it. If a Frobenius complement $H$ is not solvable, then it has a normal subgroup of index at most 2 that is isomorphic to $\mathrm{SL}_2(5) \times Z$. Here $|Z|$ is prime to 30, and all Sylow subgroups of $Z$ are cyclic. Allcock gives a complete list of the Frobenius complements in six types, with a proof [@allcock2018, Theorem 1.1 and Remark 3.12]. The list also answers a question of geometry: the same finite groups act on some sphere by isometries such that no element other than 1 has a fixed point.

::: check chk:frbg-complements
1. Which of the groups $\mathbb{Z}/4 \times \mathbb{Z}/2$, $S_3$, $\mathbb{Z}/15$ and $D_4$ are Frobenius complements?
2. Let $H$ be a Frobenius complement of order 45. Show that $H$ is cyclic.
3. A Frobenius group has a kernel that is not abelian. Which orders of $H$ from 2 to 9 does @prop:frbg-even exclude?
:::
