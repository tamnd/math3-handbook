---
title: Maximal class
---

Most groups in the last section have class 2. Now we look at the opposite end: groups whose lower central series is as long as possible. There are few of them, and for $p = 2$ we already know them all.

## How long can the series be?

Let $P$ have order $p^n$ with $n \ge 2$ and class $c$. The quotient $P/P'$ is not cyclic unless $P$ is cyclic, because $P' \le \Phi(P)$. So $|P : P'| \ge p^2$. Each of the other steps $\gamma_2 > \gamma_3 > \dots > \gamma_{c+1} = 1$ has at least the index $p$. Hence $n \ge 2 + (c - 1)$, and $c \le n - 1$.

::: definition def:pgrp-maximal-class (Maximal class, coclass) {lean="none: not in Mathlib"}
Let $P$ be a group of order $p^n$ with $n \ge 2$ and class $c$. The number $n - c$ is the **coclass** of $P$. If $n \ge 3$ and $c = n - 1$, then $P$ is a **$p$-group of maximal class**.
:::

So a group of maximal class has coclass 1, $|P : P'| = p^2$, and all other steps of its lower central series have index $p$. This leaves little freedom. If $N$ is a normal subgroup of index $p^i$ with $i \ge 2$, then $P/N$ has class at most $i - 1$, so $\gamma_i(P) \le N$. Both have index $p^i$, so $N = \gamma_i(P)$. In a group of maximal class there is only one normal subgroup of each order up to $p^{n-2}$. @fig:pgrp-class compares three classes for order 32.

::: figure fig:pgrp-class {fig=a15-pgrp-class width=0.95}
The lower central series of three groups of order 32. Each level is a factor of 2 in the order. In $D_{16}$, a group of maximal class, the first step has two levels and each other step has one, so the class is 4. The group $D_8 \times \mathbb{Z}/2$ has class 3. The group $M_{32}$ has class 2, and its first step has four levels.
:::

By @prop:pgrp-two-groups the groups $D_{2^{n-1}}$, $SD_{2^n}$ and $Q_{2^n}$ have maximal class. The next theorem says more than the converse. The first step of the series decides everything.

::: theorem thm:pgrp-maximal-class (Two-groups with a small abelian quotient) {lean="none: not in Mathlib"}
Let $P$ be a nonabelian 2-group with $|P : P'| = 4$. Then $P$ is dihedral, semidihedral or generalized quaternion. In particular these are all 2-groups of maximal class.
:::

::: proof
The plan is an induction on $|P|$. A quotient by a central subgroup of order 2 is in the list, so it has a large cyclic subgroup. We lift this subgroup to $P$. If $|P| = 8$, then $P$ is $D_4$ or $Q_8$ by @thm:pgrp-cyclic-maximal, since a nonabelian group of order 8 has an element of order 4.

Let $|P| = 2^n$ with $n \ge 4$. The last nontrivial term of the lower central series is central. Let $Z_0$ be a subgroup of order 2 in it. Then $Z_0 \le P'$, so the derived subgroup of $P/Z_0$ is $P'/Z_0$, and it has index 4. As $|P/Z_0| \ge 8$, the group $P/Z_0$ is not abelian. By the induction it is dihedral, semidihedral or generalized quaternion. So it has a cyclic subgroup of index 2, and we let $A$ be the preimage in $P$. So $|P : A| = 2$. Since $A/Z_0$ is cyclic and $Z_0$ is central, $A$ is abelian.

*The group $A$ is cyclic.* Suppose that it is not, and let $rZ_0$ generate $A/Z_0$. Then $A = Z_0 \times \langle r \rangle$, and $r$ has order $2^{n-2} \ge 4$. Let $t \in P$ be an element outside $A$. The map $f : A \to A$, $a \mapsto [t, a] = (tat^{-1})a^{-1}$ is a homomorphism, because $A$ is abelian and normal. Its kernel is $C_A(t)$. Its image $B$ is contained in $P'$. We have $tf(a)t^{-1} = f(tat^{-1})$, so $B$ is normal in $P = A\langle t \rangle$. In $P/B$ the element $t$ commutes with $A$, so $P/B$ is abelian. Hence $B = P'$, and
$$
|C_A(t)| = |A|/|P'| = 2^{n-1}/2^{n-2} = 2 .
$$
So $C_A(t) = Z_0$. The squares of the elements of $A$ form the group $\langle r^2 \rangle \ne 1$, which is characteristic in $A$. So it is normal in $P$, and its only element $y$ of order 2 is central in $P$. This gives $y \in C_A(t) = Z_0$. But $y \in \langle r \rangle$ and $\langle r \rangle \cap Z_0 = 1$, a contradiction.

So $P$ is a nonabelian group with a cyclic subgroup of index 2. By @thm:pgrp-cyclic-maximal it is one of the three groups or $M_{2^n}$. The last case is excluded, because $|M_{2^n} : M_{2^n}'| = 2^{n-1} \ge 8$.
:::

In the proof the same calculation is used that gives $|P| = p|P'||Z(P)|$ for groups with an abelian subgroup of index $p$, see @exr:pgrp-abelian-index-p. For odd $p$ there are many more groups of maximal class. The Sylow $p$-subgroup of $S_{p^2}$ is one of them, by @exr:pgrp-sylow-p-squared. Blackburn studied them in 1958 [@blackburn1958].

## The fourteen groups of order 16

We now have enough invariants to separate all groups of order 16. The table sorts them by class and by $d(P)$. The last columns give the number of elements of order 2, 4, 8 and 16.

| Group | Class | $d(P)$ | 2 | 4 | 8 | 16 |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{Z}/16$ | 1 | 1 | 1 | 2 | 4 | 8 |
| $\mathbb{Z}/8 \times \mathbb{Z}/2$ | 1 | 2 | 3 | 4 | 8 | 0 |
| $\mathbb{Z}/4 \times \mathbb{Z}/4$ | 1 | 2 | 3 | 12 | 0 | 0 |
| $\mathbb{Z}/4 \times (\mathbb{Z}/2)^2$ | 1 | 3 | 7 | 8 | 0 | 0 |
| $(\mathbb{Z}/2)^4$ | 1 | 4 | 15 | 0 | 0 | 0 |
| $D_4 \times \mathbb{Z}/2$ | 2 | 3 | 11 | 4 | 0 | 0 |
| $Q_8 \times \mathbb{Z}/2$ | 2 | 3 | 3 | 12 | 0 | 0 |
| $D_4 \circ \mathbb{Z}/4$ | 2 | 3 | 7 | 8 | 0 | 0 |
| $\mathbb{Z}/4 \rtimes \mathbb{Z}/4$ | 2 | 2 | 3 | 12 | 0 | 0 |
| $M_{16}$ | 2 | 2 | 3 | 4 | 8 | 0 |
| $(\mathbb{Z}/2)^2 \rtimes \mathbb{Z}/4$ | 2 | 2 | 7 | 8 | 0 | 0 |
| $D_8$ | 3 | 2 | 9 | 2 | 4 | 0 |
| $SD_{16}$ | 3 | 2 | 5 | 6 | 4 | 0 |
| $Q_{16}$ | 3 | 2 | 1 | 10 | 4 | 0 |

In $D_4 \circ \mathbb{Z}/4$ the subgroup of order 2 in $\mathbb{Z}/4$ is glued to $Z(D_4)$. In $\mathbb{Z}/4 \rtimes \mathbb{Z}/4$ a generator acts by $r \mapsto r^{-1}$. In $(\mathbb{Z}/2)^2 \rtimes \mathbb{Z}/4$ a generator exchanges two basis vectors. No two rows agree, so the 14 groups are pairwise different. The Go package of this chapter builds all of them and checks the table. That there is no further group is a finite calculation, which we do not do here [@besche2002].

## Coclass

The groups of maximal class have coclass 1. What about a fixed coclass $r$? For $p = 2$ and $r = 1$ each group has a cyclic subgroup of index 2, whatever its order is. Leedham-Green and Newman conjectured in 1980 that for every fixed coclass the groups are abelian up to a bounded part, in a sense that we now make precise [@leedhamgreennewman1980]. The conjecture is now a theorem, proved by Leedham-Green and by Shalev in 1994 [@leedhamgreen1994; @shalev1994].

There is a function $f(p, r)$ such that every $p$-group $P$ of coclass $r$ has a normal subgroup $N$ of class at most 2 with $|P : N| \le f(p, r)$. For $p = 2$ the subgroup $N$ can be chosen abelian.

We do not prove this here. It says that a $p$-group of large order and small coclass is close to an abelian group, with a bounded part on top. So the two numbers $n$ and $c$ divide the world of $p$-groups. Where $n - c$ is small, there is a structure theory. Where $c$ is small and $n$ is large, there are so many groups that one can only count them.

::: check chk:pgrp-maximal-class
1. What is the coclass of $\mathbb{Z}/p^n$, and of an extraspecial group of order $p^{1+2n}$?
2. A 2-group $P$ has $P/P' \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ and exactly five elements of order 2. Which groups are possible?
3. How many normal subgroups has a 2-group of maximal class of order $2^n$?
:::
