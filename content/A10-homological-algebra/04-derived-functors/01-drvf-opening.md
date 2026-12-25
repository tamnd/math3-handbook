---
title: Where the lost element goes
---

## The obstruction of a fixed class

Let $C_2 = \{1, s\}$. A module over the group ring $\mathbb{Z}[C_2]$ is an abelian group $A$ with an automorphism $s$ such that $s^2 = 1$. Its *invariants* are the elements that $s$ fixes, and we write $A^{C_2}$ for the group of these. A homomorphism of modules sends invariants to invariants, so $A \mapsto A^{C_2}$ is a functor. It is left exact, since $A^{C_2}$ is the kernel of $s - 1$ on $A$.

Let $0 \to A \to B \to C \to 0$ be an exact sequence of such modules, with $A \subseteq B$, and let $c \in C$ be invariant. When does $c$ come from an invariant of $B$? Take any lift $b \in B$. Then
$$ a = sb - b $$ {#eq:drvf-lift}
goes to $sc - c = 0$ in $C$, so $a \in A$. The lift $b$ is invariant exactly when $a = 0$. Any other lift is $b + a'$ with $a' \in A$, and it changes $a$ to $a + (sa' - a')$. So an invariant lift exists exactly when $a$ has the form $sa' - a'$ with $a' \in A$.

The element $a$ has one more property. Since $s^2 = 1$, $sa + a = (b - sb) + (sb - b) = 0$. So $a$ defines a class in the group
$$ T^1(A) = \{ a \in A : sa = -a \} \,/\, \{ sa' - a' : a' \in A \} , $$ {#eq:drvf-t1}
the class does not depend on the lift, and it is $0$ exactly when $c$ comes from $B^{C_2}$. The group $T^1(A)$ knows nothing about $B$ and $C$. It is the place where lost elements go, for every sequence that begins with $A$.

::: example ex:drvf-opening (The sign action)
Let $\mathbb{Z}^-$ be $\mathbb{Z}$ with $s = -1$. Then every $a$ satisfies $sa = -a$, and $sa' - a' = -2a'$. So $T^1(\mathbb{Z}^-) = \mathbb{Z}/2$. In the sequence $0 \to \mathbb{Z}^- \xrightarrow{2} \mathbb{Z}^- \to \mathbb{Z}/2 \to 0$ the class $c = 1$ has the lift $b = 1$, and $sb - b = -2$ is the image of $-1$. So the lost class goes to the generator of $\mathbb{Z}/2$, and the five groups form the exact sequence
$$ 0 \to 0 \to 0 \to \mathbb{Z}/2 \xrightarrow{\ \sim\ } T^1(\mathbb{Z}^-) . $$
With the trivial action, $s = 1$ on $\mathbb{Z}$, the group $T^1(\mathbb{Z})$ is $\{a : 2a = 0\} = 0$, and nothing can be lost.
:::

## A complex behind the group

The group $T^1(A)$ is a cocycle group modulo a coboundary group. Its complex is
$$ A \xrightarrow{\ s - 1\ } A \xrightarrow{\ s + 1\ } A \xrightarrow{\ s - 1\ } A \xrightarrow{\ s + 1\ } \cdots $$ {#eq:drvf-c2-complex}
with the first term in degree $0$. The composites are $s^2 - 1 = 0$. The cohomology in degree $0$ is $A^{C_2}$, and in degree $1$ it is $T^1(A)$. So the lost elements come from the long exact cohomology sequence of a short exact sequence of complexes. The complex continues, and we may expect groups $T^2, T^3, \dots$ as well.

For this one functor we had luck: a formula with $s$. The questions of the chapter are about every left exact functor $F$.

1. Is there always a group, depending on $A$ and $F$ only, that takes the lost elements? @sec:drvf-derived builds a sequence of such groups.
2. Are they the only ones? Is $T^1$ one of them? @sec:drvf-universal answers both questions.
3. How does one compute them without injective objects, which are large? @sec:drvf-acyclic has the tool.

::: check chk:drvf-opening
1. Let $s$ exchange the two coordinates of $A = \mathbb{Z}^2$. Compute $T^1(A)$.
2. Let $A$ be a module over $\mathbb{Z}[C_2]$ on which multiplication by $2$ is bijective. Why is $T^1(A) = 0$?
:::
