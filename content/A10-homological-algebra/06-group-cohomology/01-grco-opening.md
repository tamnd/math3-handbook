---
title: How many groups sit over one kernel?
---

## One square decides

Let $E$ be a group with an abelian normal subgroup $A$ and a quotient $G = E/A$ of order $2$. We write $A$ additively, but the product of two elements of $E$ as $xy$. Choose an element $u \in E$ outside $A$. Then every element of $E$ is $a$ or $au$ with $a \in A$, in exactly one way. Two data determine the products.

1. *The action.* Conjugation $a \mapsto uau^{-1}$ is an automorphism $s$ of $A$. It does not depend on $u$, since every other choice is $bu$ with $b \in A$, and $A$ is abelian. Since $u^2 \in A$, we have $s^2 = 1$. So $A$ is a module over $\mathbb{Z}[C_2]$.
2. *The square.* The element $a = u^2$ lies in $A$, and $sa = u u^2 u^{-1} = a$. So $a \in A^{C_2}$.

Let a second group have the same $A$, $s$ and $a$, with the chosen element $v$. Then $xu^i \mapsto xv^i$ for $x \in A$ and $i \in \{0, 1\}$ is an isomorphism, because both groups have the same rules $ux = s(x)u$ and $u^2 = a$. But $u$ was a choice. For $u' = bu$,
$$ u'^2 = b \cdot ubu^{-1} \cdot u^2 = (b + sb) + a . $$ {#eq:grco-square}
So $E$ defines a class in the group
$$ T^2(A) = \{ a \in A : sa = a \} \,/\, \{ b + sb : b \in A \} , $$
and this class, with the action, determines $E$. We know this group. It is the cohomology in degree $2$ of the complex @eq:drvf-c2-complex, whose cohomology in degree $1$ was the place of the lost elements.

::: example ex:grco-opening (The four groups)
Let $A = \mathbb{Z}/4$. Its automorphisms are $1$ and $-1$, so there are two actions.

*The trivial action.* All $a$ are fixed, and $b + sb = 2b$. So $T^2(A) = \mathbb{Z}/2$. The class of $a = 0$ has $u^2 = 1$, and $u$ commutes with $A$: the group is $C_4 \times C_2$. The class of $a = 1$ has an element $u$ whose square generates $A$: the group is $C_8$.

*The inversion.* The fixed elements are $0$ and $2$, and $b + sb = 0$. So $T^2(A) = \mathbb{Z}/2$ again. The class of $a = 0$ has $u^2 = 1$ and $uxu^{-1} = x^{-1}$: this is $D_4$. The class of $a = 2$ has $u^2 = x^2$ and $uxu^{-1} = x^{-1}$: this is $Q_8$.
:::

So the list is complete. The action separates the pairs, and a class in a group of order $2$ separates the two groups of a pair. There is a second way to read @eq:grco-square. An element $u$ with $u^2 = 1$ exists exactly when the class is $0$. Then $\{1, u\}$ is a complement of $A$, and $E$ is a semidirect product.

## Every group and every module

The calculation used that $C_2$ has one generator with one relation. For another group $G$ we have to choose a representative $u_g$ for each $g \in G$, and we have to compare $u_gu_h$ with $u_{gh}$. The invariants $A^G$ still form a left exact functor of $A$, so it has derived functors. This chapter answers four questions about them.

1. How does one compute these groups for every $G$? @sec:grco-definition has one complex that always works, and @sec:grco-cyclic has short ones for cyclic and free groups.
2. What do they count? Complements in degree $1$ (@sec:grco-h1), and extensions in degree $2$ (@sec:grco-h2).
3. How do the groups for $G$ and for its subgroups and quotients compare? @sec:grco-subgroups and @sec:grco-cup.
4. What do they say when $G$ is a Galois group? @sec:grco-galois and @sec:grco-brauer.

::: check chk:grco-opening
1. Find all groups with a normal subgroup of order $3$ and a quotient of order $2$ by this method.
2. Let $A = \mathbb{Z}$. Find the groups $E$ for both actions of $C_2$ on $\mathbb{Z}$.
3. In $Q_8$ every element outside $A = \langle i \rangle$ has the square $-1$. Which part of @eq:grco-square explains this?
:::
