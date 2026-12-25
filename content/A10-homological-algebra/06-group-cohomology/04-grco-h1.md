---
title: The first group and complements
---

## Complements in a semidirect product

Let $A$ be a $G$-module. The semidirect product $E = A \rtimes G$ is the set $A \times G$ with
$$ (a, g)(b, h) = (a + gb, \, gh) . $$ {#eq:grco-semidirect}
It contains $A$ as the normal subgroup of the $(a, 1)$, and the elements $(0, g)$ form a complement of $A$. How many other complements are there?

::: theorem thm:grco-complements (Complements and the first cohomology group) {lean="none: the proof is long and is left to a later pass"}
Let $E = A \rtimes G$. The map
$$ f \mapsto H_f = \{ (f(g), g) : g \in G \} $$
is a bijection from the crossed homomorphisms $G \to A$ to the complements of $A$ in $E$. Two complements $H_f$ and $H_{f'}$ are conjugate in $E$ exactly when $f$ and $f'$ have the same class. So $H^1(G, A)$ is in bijection with the set of conjugacy classes of complements.
:::

::: proof
A complement $H$ meets $A$ only in the identity, and $AH = E$. So the projection $E \to G$ maps $H$ bijectively to $G$, and $H$ has exactly one element $(f(g), g)$ for each $g$. By @eq:grco-semidirect the set of these elements is closed under products exactly when $f(gh) = f(g) + gf(h)$. A set $H_f$ with a crossed $f$ is a subgroup: it is the image of the homomorphism $g \mapsto (f(g), g)$.

For $a \in A$ we compute
$$ (a, 1)(f(g), g)(-a, 1) = (f(g) - (ga - a), \, g) . $$ {#eq:grco-conjugate}
So conjugation by $(a, 1)$ changes $f$ by the principal crossed homomorphism of $a$, up to the sign. Each element of $E$ is $(a, 1)x$ with $a \in A$ and $x \in H_f$, and $x$ does not move $H_f$. So the conjugates of $H_f$ in $E$ are the $H_{f'}$ with $f' - f$ principal.
:::

::: example ex:grco-complements (Reflections)
Let $D_n = \mathbb{Z}/n \rtimes C_2$ be the dihedral group of order $2n$ with $n \geq 3$, where $s$ acts by $-1$. A complement of the rotations is $\{1, t\}$ for a reflection $t$, so there are $n$ complements. By @thm:grco-cyclic, $N = 1 + s = 0$ on $\mathbb{Z}/n$, and $H^1(C_2, \mathbb{Z}/n) = (\mathbb{Z}/n)/2(\mathbb{Z}/n)$.

For odd $n$ this group is $0$. So all reflections are conjugate, and each axis passes through one corner of the polygon. For even $n$ it has two elements. There are two classes of reflections: the axes through two corners, and the axes through the midpoints of two sides. @fig:grco-complements shows $D_3$.
:::

::: figure fig:grco-complements {fig=a10-grco-complements width=0.95}
Two complements of the rotations in $D_3$. Left: the reflection in the vertical axis, with the crossed homomorphism $f(s) = 0$. Right: the reflection in another axis, with $f(s) = 2$. The rotation $r$ by $120$ degrees carries the first axis to the second one, and it conjugates one complement to the other.
:::

## Two more readings

*Automorphisms.* Let $E$ be any group with $A$ as an abelian normal subgroup and $E/A = G$. Let $\pi\colon E \to G$ be the projection. If $f$ is a crossed homomorphism, then $x \mapsto f(\pi(x))x$ is an automorphism of $E$ that is the identity on $A$ and on $G$. Each automorphism of $E$ with these two properties has this form, and the principal $f$ give the conjugations by elements of $A$. So $H^1(G, A)$ is the group of these automorphisms modulo the conjugations by $A$ (@exr:grco-automorphisms).

*Fixed points.* A crossed homomorphism $f$ defines an action of $G$ on the set $A$ by the affine maps
$$ g \ast x = gx + f(g) , $$ {#eq:grco-affine}
since $g \ast (h \ast x) = ghx + gf(h) + f(g) = gh \ast x$. A point $x$ is fixed exactly when $f(g) = x - gx$ for all $g$, that is, when $f$ is the principal crossed homomorphism of $-x$. So the class of $f$ in $H^1(G, A)$ is $0$ exactly when the affine action has a fixed point.

Suppose now that $G$ is finite and that $A$ is a vector space over $\mathbb{Q}$. The center of mass
$$ x = \frac{1}{\lvert G \rvert} \sum_{h \in G} h \ast 0 = \frac{1}{\lvert G \rvert} \sum_{h \in G} f(h) $$
of the orbit of $0$ is fixed, because affine maps respect centers of mass. So $H^1(G, A) = 0$. This mean value over the group will work in every positive degree, and it only needs that $\lvert G \rvert$ is invertible on $A$ (@lem:grco-average).

::: check chk:grco-h1
1. How many complements does $A$ have in $A \times G$, where the action of $G$ on $A$ is trivial? When are two of them conjugate?
2. The group $C_2$ exchanges the two coordinates of $A = (\mathbb{Z}/3)^2$. How many complements does $A$ have in $A \rtimes C_2$, and how many classes are there?
3. The group $\mathbb{Z}$ acts on $\mathbb{R}$ by $n \ast x = x + n$. Which class in $H^1(\mathbb{Z}, \mathbb{R})$ is this, and why is it not $0$?
:::
