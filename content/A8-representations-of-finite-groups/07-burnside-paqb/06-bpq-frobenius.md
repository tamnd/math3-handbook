---
title: Frobenius groups
---

Characters also prove a second theorem about the structure of groups. In $F_{20}$, the maps $x \mapsto ax$ form a subgroup $H$ of order $4$, and the translations $x \mapsto x + b$ fill the rest of $F_{20}$ with the conjugates of $H$. The translations form a normal subgroup. Frobenius proved in 1901 that this always happens when the conjugates of a subgroup meet only in $1$ [@frobenius1901].

## The definition

::: definition def:bpq-frobenius-group (Frobenius group)
A **Frobenius group** is a finite group $G$ with a subgroup $H$, where $1 \ne H \ne G$ and $H \cap gHg^{-1} = 1$ for each $g \in G$ with $g \notin H$. The subgroup $H$ is a **Frobenius complement**. The set
$$ N = \Bigl(G \setminus \bigcup_{g \in G} gHg^{-1}\Bigr) \cup \{1\} $$
is the **Frobenius kernel**.
:::

::: lean def:bpq-frobenius-group
:::

Frobenius groups come from actions. Let $G$ act transitively on a set $X$ with $|X| > 1$, so that no element other than $1$ fixes two points, and some element other than $1$ fixes a point. Let $H$ be the stabilizer of $x \in X$. For $g \notin H$, the group $gHg^{-1}$ is the stabilizer of $gx \ne x$. So $H \cap gHg^{-1}$ fixes two points and is $1$. Then $G$ is a Frobenius group, and $N$ consists of $1$ and the elements that fix no point.

1. $S_3$ on three points, with $H = \langle (1\ 2) \rangle$. The kernel is $A_3$.
2. $A_4$ on four points, with $H = \langle (1\ 2\ 3) \rangle$. A $3$-cycle fixes one point, and $(1\ 2)(3\ 4)$ fixes none. The kernel is $V_4$.
3. The maps $x \mapsto ax + b$ of a finite field $\mathbb{F}_q$, with $a$ in a subgroup $A \ne 1$ of $\mathbb{F}_q^\times$. A map with $a \ne 1$ fixes the one point $b/(1 - a)$, and a translation with $b \ne 0$ fixes none. So $H = \{x \mapsto ax\}$, and the kernel is the group of translations. For $q = 5$ and $A = \mathbb{F}_5^\times$ this is $F_{20}$.

@fig:bpq-frobenius shows $F_{20}$. @fig:bpq-a4 shows $A_4$ as the rotations of a tetrahedron. There $H$ turns about the axis through one vertex, and the kernel consists of $1$ and the half turns about the three axes through the midpoints of opposite edges.

::: figure fig:bpq-frobenius {fig=a8-bpq-frobenius width=0.95}
The group $F_{20}$ acting on $\mathbb{Z}/5$. Left: the pentagon of the five points, with arrows for the map $x \mapsto 2x$ of $H$, which fixes $0$. Each conjugate of $H$ fixes one point, and the translations fix none. Right: the $20$ elements, split into $1$, the $3$ elements other than $1$ of each of the five conjugates of $H$, and the $4$ translations other than $1$. With $1$, the translations form the kernel $N$ of order $5$.
:::

::: figure fig:bpq-a4 {fig=a8-bpq-a4 width=0.7}
The group $A_4$ as the rotations of a regular tetrahedron. The complement $H$ of order $3$ turns about the axis through the top vertex and the center of the opposite face. The kernel $V_4$ consists of $1$ and the three half turns about the axes through the midpoints of opposite edges.
:::

## Counting the kernel

Let $G$ be a Frobenius group with the complement $H$ and the kernel $N$, and let $n = [G : H]$. If $g \notin H$, then $gHg^{-1} \cap H = 1 \ne H$, so $g$ does not normalize $H$. So $N_G(H) = H$, and $H$ has $n$ conjugates. Two of them, $xHx^{-1} \ne yHy^{-1}$, meet in $1$, since $y^{-1}x \notin H$. So the conjugates contain $n(|H| - 1)$ elements other than $1$, and
$$ |N| = |G| - n(|H| - 1) = n . $$
So $|N||H| = |G|$, and $N \cap H = 1$. But it is not clear that $N$ is closed under products.

::: theorem thm:bpq-frobenius-kernel (Frobenius's theorem) {lean="none: Frobenius's theorem on the kernel is not in Mathlib, and its proof by characters is long and left to a later pass"}
The kernel $N$ of a Frobenius group $G$ with complement $H$ is a normal subgroup, with $G = NH$ and $N \cap H = 1$.
:::

::: proof
First let $\beta$ be a class function on $H$, and compute $\operatorname{Ind}_H^G\beta$ by @def:indr-induced-character. Let $h \in H$ with $h \ne 1$. If $x^{-1}hx \in H$, then $x^{-1}hx \in H \cap x^{-1}Hx$ is not $1$, so $x \in H$. So the sum runs over $x \in H$, each with the term $\beta(h)$, and $\operatorname{Ind}_H^G\beta(h) = \beta(h)$. An element $g \ne 1$ of $N$ has no conjugate in $H$, so $\operatorname{Ind}_H^G\beta(g) = 0$.

Let $\psi \in \operatorname{Irr}(H)$, and put
$$ \theta = \operatorname{Ind}_H^G\bigl(\psi - \psi(1)1_H\bigr) + \psi(1)1_G . $$
This is a difference of characters by @thm:indr-induced-character. At $1$ it takes the value $n \cdot 0 + \psi(1) = \psi(1)$. At $h \in H$ with $h \ne 1$, it takes $\psi(h) - \psi(1) + \psi(1) = \psi(h)$. On $N$ it takes the value $\psi(1)$. Each element other than $1$ lies in $N$ or in one conjugate of $H$. On $N$ the sum of $|\theta|^2$ is $n\psi(1)^2$. On each conjugate of $H$, without $1$, it is $|H| - \psi(1)^2$, since $\langle \psi, \psi \rangle = 1$. So
$$ \sum_{g \in G} |\theta(g)|^2 = n\psi(1)^2 + n\bigl(|H| - \psi(1)^2\bigr) = |G| , $$
and $\langle \theta, \theta \rangle = 1$. Since $\theta(1) > 0$, $\theta$ is irreducible by @prop:chor-virtual-irreducible. Call it $\theta_\psi$.

Let $K$ be the intersection of the kernels of the $\theta_\psi$, a normal subgroup by @prop:ctab-kernel. Each $\theta_\psi$ is $\theta_\psi(1)$ on $N$, so $N \subseteq K$. Let $g \notin N$, so that $g$ is conjugate to some $h \in H$ with $h \ne 1$. If $\psi(h) = \psi(1)$ for all $\psi \in \operatorname{Irr}(H)$, then the columns of $h$ and $1$ in the table of $H$ give $\sum_\psi \psi(1)\psi(h) = |H| \ne 0$, against @thm:ctab-column-orthogonality. So $\theta_\psi(h) \ne \theta_\psi(1)$ for some $\psi$, and $g \notin K$. So $N = K$. Finally $|NH| = |N||H| = |G|$ since $N \cap H = 1$, so $G = NH$.
:::

The **Frobenius kernel** is thus a normal subgroup with $H$ as a complement. For $F_{20}$, let $\psi$ be the character of $H \cong C_4$ with $\psi(x \mapsto 2x) = i$. On the classes of $1$, $x + 1$, $4x$, $2x$ and $3x$, with the sizes $1, 4, 5, 5, 5$, the character $\theta_\psi$ takes the values $1, 1, -1, i, -i$. Its norm is $(1 + 4 + 5 + 5 + 5)/20 = 1$. It is the linear character $\chi_1$ of Chapter 5, and its kernel is the group of translations.

The characters $\theta_\psi$ are $\psi(1)$ on $N$, so they come from $G/N \cong H$. The other characters of $G$ need more work. Take the maps $x \mapsto ax + b$ of $\mathbb{F}_7$ with $a \in \{1, 2, 4\}$, a Frobenius group of order $21$ with $|H| = 3$. The $7$ conjugates of $H$ hold $7 \cdot 2 = 14$ elements other than $1$, and the kernel holds the other $21 - 14 = 7$. The group has $5$ classes: $\{1\}$, two classes of $3$ translations, and the $7$ maps with $a = 2$ and the $7$ maps with $a = 4$. The three $\theta_\psi$ are linear. The other two characters have squared degrees adding up to $21 - 3 = 18$, and each degree divides $21$ by @thm:bpq-degree-divides. So both have degree $3$.

The proof never shows directly that a product of two elements of $N$ lies in $N$. It finds $N$ as an intersection of kernels of characters. The condition on the conjugates of $H$ enters through the norm of $\theta_\psi$. No proof of Frobenius's theorem without characters is known. Proofs that use only group theory cover special cases, such as a solvable complement or a complement of even order.

::: check chk:bpq-frobenius
1. Show that $D_5$ is a Frobenius group, with a reflection generating $H$. What is its kernel?
2. Is $S_4$, acting on four points, a Frobenius group with $H = S_3$?
3. For $A_4$ with $H = \langle (1\ 2\ 3) \rangle$, compute $\theta_\psi$ for $\psi((1\ 2\ 3)) = \omega$.
:::
