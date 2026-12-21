---
title: A shear that will not split
---

A subrepresentation $W$ of $V$ has an invariant complement when $V = W \oplus U$ for a subrepresentation $U$.

## The swap over the real numbers

Let $C_2 = \{1, s\}$ act on $\mathbb{R}^2$ by $s(x, y) = (y, x)$. The line $W$ of $(1, 1)$ is a subrepresentation. To find a complement, start with any projection onto $W$, for example $\pi(x, y) = (x, x)$. Its image is $W$, and $\pi$ is the identity on $W$, but its kernel is the $y$-axis, which $s$ moves to the $x$-axis. So $\pi$ is not an intertwining map: $s\pi \neq \pi s$. Now average $\pi$ over the group:
$$ \bar{\pi} = \tfrac{1}{2}\left(\pi + s\pi s^{-1}\right), \qquad s\pi s^{-1}(x, y) = s\pi(y, x) = (y, y), \qquad \bar{\pi}(x, y) = \left(\tfrac{x + y}{2}, \tfrac{x + y}{2}\right) . $$
The map $\bar{\pi}$ has three properties. Its image is $W$. It is the identity on $W$, since $\pi$ and $s\pi s^{-1}$ both are. And it commutes with $s$, since $s\bar{\pi}s^{-1} = \tfrac{1}{2}(s\pi s^{-1} + \pi) = \bar{\pi}$. So $\bar{\pi}$ is a projection onto $W$ and an intertwining map, and its kernel, the line $U$ of $(1, -1)$, is a subrepresentation by @prop:rgal-kernel-image. Thus $\mathbb{R}^2 = W \oplus U$. In the right panel of @fig:msk-opening, $\bar{\pi}v$ is the midpoint of $v$ and $sv$.

## The shear over the field with two elements

Let $C_2 = \{1, g\}$ act on $\mathbb{F}_2^2$ by the shear $g \mapsto A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, and let $W$ be the line of $e_1$. Any projection onto $W$ has the form $\pi(x, y) = (x + cy, 0)$ for some $c \in \mathbb{F}_2$. Since $A^{-1} = A$,
$$ A\pi A^{-1}(x, y) = A\pi(x + y, y) = (x + y + cy, 0), \qquad \pi + A\pi A^{-1} = \begin{pmatrix} 2 & 1 + 2c \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} . $$
The sum commutes with $A$, but on $W$ it is $2 = 0$ times the identity, so it kills $W$ instead of fixing it. Over $\mathbb{R}$ we divided the sum by $2 = |C_2|$. In $\mathbb{F}_2$ we cannot divide by $2$. This is no failure of the method: by @sec:rgal-small no invariant complement of $W$ exists. The sum of the conjugates of a projection is $|G|$ times the identity on $W$, and the whole chapter turns on whether $|G|$ is invertible in $k$.

## Completely reducible representations

::: definition def:msk-completely-reducible (Completely reducible representation)
A representation $V$ of $G$ over $k$ is **completely reducible** when it is a direct sum $V = V_1 \oplus \dots \oplus V_m$ of irreducible subrepresentations. The zero representation is the empty sum.
:::

By @thm:rgal-modules a representation is a $k[G]$-module, and $V$ is completely reducible exactly when this module is semisimple. So A6, @thm:ssm-equivalent, applies: $V$ is completely reducible exactly when every subrepresentation of $V$ has an invariant complement. The swap is completely reducible, as $\mathbb{R}^2 = W \oplus U$. The shear over $\mathbb{F}_2$ is not, since its only irreducible subrepresentation is $W$, and $W \neq \mathbb{F}_2^2$. A subrepresentation and a quotient of a completely reducible representation are completely reducible, by A6, @prop:ssm-sub-quotient.

## The shear as a module over a polynomial ring

The group $C_2$ is cyclic, so a representation of $C_2$ is one matrix $A$ with $A^2 = I$. A4 studies one matrix through the module $V_A$ over $k[x]$, with $f \cdot v = f(A)v$ (A4, @def:canf-module-of-operator). The polynomial $x^2 - 1$ kills $V_A$, and $k[C_2] \cong k[x]/(x^2 - 1)$.

- For the swap over $\mathbb{R}$, $x^2 - 1 = (x - 1)(x + 1)$ has two distinct roots, and $V_s \cong \mathbb{R}[x]/(x - 1) \oplus \mathbb{R}[x]/(x + 1)$. These are the lines $W$ and $U$.
- For the shear over $\mathbb{F}_2$, $x^2 - 1 = (x + 1)^2$. The vector $e_2$ generates $V_A$, since $(A + I)e_2 = e_1$, so $V_A \cong \mathbb{F}_2[x]/((x + 1)^2)$. This is one elementary divisor in the form of A4, @thm:snf-elementary. The module is indecomposable, but it is not simple.

So for cyclic groups the structure theorem of A4, Chapter 9, already sees the difference. For a group that is not cyclic, $k[G]$ is not a quotient of $k[x]$. When $G$ is not abelian, $k[G]$ is not even commutative, and the structure theorem of A4 does not hold for group rings in this form. Maschke's theorem replaces it: it does not describe all modules, but it says that all of them are semisimple when the characteristic does not divide $|G|$.

::: check chk:msk-opening
1. For the swap, average the projection $\pi(x, y) = (y, y)$ onto $W$. Do you get the same $\bar{\pi}$?
2. Over $\mathbb{F}_3$, the shear $A$ has order $3$. Is $\pi + A\pi A^{-1} + A^2\pi A^{-2}$ the identity on $W$, or $0$?
3. Is the representation $g \mapsto -1$ of $C_2$ on $\mathbb{R}$ completely reducible?
:::
