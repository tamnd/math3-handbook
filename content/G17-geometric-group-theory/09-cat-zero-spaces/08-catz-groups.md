---
title: CAT(0) groups
---

::: definition def:catz-group (CAT(0) group)
A group $G$ is a **CAT(0) group** if it acts geometrically on some CAT(0) space.
:::

By @lem:catz-proper and @thm:qiso-svarc-milnor such a group is finitely generated. It has only finitely many conjugacy classes of finite subgroups (@cor:catz-finite-subgroups), and for a subgroup $\mathbb{Z}^n$ the space contains a flat $E^n$ (@cor:catz-flat-planes). If $G$ acts geometrically on $X$ and $H$ on $Y$, then $G \times H$ acts geometrically on $X \times Y$. So $G \times H$ is a CAT(0) group too, and so is each subgroup of finite index in $G$.

The property is not a quasi-isometry invariant. The fundamental group of the unit tangent bundle of a closed surface of genus $g \geq 2$ is quasi-isometric to $\pi_1(M_g) \times \mathbb{Z}$, which is a CAT(0) group. But it is not one itself [@bridsonhaefliger1999, Section III.$\Gamma$.4]. Is each hyperbolic group a CAT(0) group? This question has been open for a long time. A preprint of OpenAI from September 2026 claims that the answer is no [@openai2026f]. It is not refereed, and we have not checked the proof.

## Obstacles

::: corollary cor:catz-undistorted (Elements of infinite order are not distorted)
Let $G$ be a CAT(0) group with a finite generating set $S$, and let $g \in G$ have infinite order. Then there is $\epsilon > 0$ with
$$ |g^n|_S \geq \epsilon |n| \qquad \text{for all } n \in \mathbb{Z} . $$
:::

::: proof
Let $G$ act geometrically on the CAT(0) space $X$, let $x \in X$, and let $\lambda$ be the largest of the numbers $d(x, sx)$ for $s \in S$. If $h = s_1 \cdots s_k$ with $s_i \in S^{\pm1}$, then the points $x, s_1x, s_1s_2x, \dots, hx$ have consecutive distances of at most $\lambda$, so $d(x, hx) \leq \lambda|h|_S$. With @prop:catz-axis we get $\lambda|g^n|_S \geq d(x, g^nx) \geq \ell(g^n) = |n|\,\ell(g)$. Here $\ell(g) > 0$ by @prop:catz-geometric, so also $\lambda > 0$. Take $\epsilon = \frac{\ell(g)}{\lambda}$.
:::

::: proposition prop:catz-not-groups (Two groups that do not fit)
Neither the Heisenberg group $H$ nor $BS(1, 2)$ is isomorphic to a subgroup of a CAT(0) group.
:::

::: proof
Let $G$ be a CAT(0) group with a finite generating set $S$.

*The Heisenberg group.* Suppose that $H \subseteq G$. Let $C$ be the largest word length in $G$ of the generators $x, y$ of $H$. The central element $z = [x, y]$ has infinite order, and $z^{n^2}$ is a product of at most $4n$ factors $x^{\pm1}, y^{\pm1}$ (@prop:wmet-heisenberg-centre). So $|z^{n^2}|_S \leq 4Cn$. By @cor:catz-undistorted it is at least $\epsilon n^2$. This is false for $n > \frac{4C}{\epsilon}$.

*The group $BS(1, 2)$.* Suppose that $a, t \in G$ satisfy $tat^{-1} = a^2$. By @eq:catz-conjugate and @prop:catz-axis $\ell(a) = \ell(tat^{-1}) = \ell(a^2) = 2\ell(a)$. So $\ell(a) = 0$, and $a$ has finite order by @prop:catz-geometric. But in $BS(1, 2)$ the element $a$ has infinite order (@prop:wmet-bs-normal).
:::

The second argument works for each relation $ta^pt^{-1} = a^q$ with $|p| \neq |q|$. By @cor:catz-undistorted a CAT(0) group has no distorted cyclic subgroup (@def:wmet-distortion).

Flat planes give another obstacle, which needs no distortion.

::: example ex:catz-gersten (Automorphisms of free groups)
Let $F$ be free on $a, b, c$. Let $\varphi$ be the automorphism with $\varphi(a) = a$, $\varphi(b) = ba$ and $\varphi(c) = ca^2$, and let $\Gamma = F \rtimes \mathbb{Z}$, where the generator $t$ of $\mathbb{Z}$ acts by $\varphi$. From $tbt^{-1} = ba$ and $tct^{-1} = ca^2$ we get
$$ b^{-1}tb = at , \qquad c^{-1}tc = a^2t . $$
Suppose that $\Gamma$ is a subgroup of a CAT(0) group. Then @thm:catz-flat-torus applies to $\langle a, t \rangle \cong \mathbb{Z}^2$. Let $u = \tau(t)$ and $v = \tau(a) \neq 0$ be the translation vectors in $\mathbb{R}^2$. The elements $t, at, a^2t$ are conjugate, so the three vectors $u$, $u + v$, $u + 2v$ have the same length. But a line and a circle have at most two common points. So $\Gamma$ is not a subgroup of a CAT(0) group.

The conjugations by elements of $F$ and the powers of $\varphi$ generate a copy of $\Gamma$ in $\operatorname{Aut}(F_3)$: no power $\varphi^k$ with $k \neq 0$ is a conjugation, since it fixes $a$ and maps $b$ to $ba^k$. For $n \geq 3$ the group $\operatorname{Aut}(F_n)$ contains $\operatorname{Aut}(F_3)$, so it is not a CAT(0) group. This is a theorem of Gersten [@gersten1994].
:::

## A table

| Group | CAT(0) group? | Reason |
|---|---|---|
| finite groups | yes | a point |
| $\mathbb{Z}^n$ | yes | $E^n$ |
| free groups $F_n$, $n \geq 1$ | yes | the tree of the Cayley graph |
| $\pi_1(M_g)$, $g \geq 2$ | yes | $\mathbb{H}^2$ (@thm:qiso-octagon) |
| $F_2 \times F_2$ | yes | a product of two trees (@exr:catz-two-trees) |
| braid group $B_3$ | yes | a tree times a line (@exr:catz-braids) |
| braid groups $B_n$, $n \leq 7$ | yes | [@haettelkielakschwer2016; @jeong2023] |
| $H$, $BS(1, 2)$ | no | @prop:catz-not-groups |
| $SL(n, \mathbb{Z})$, $n \geq 3$ | no | contains $H$ |
| $\operatorname{Aut}(F_2)$ | yes | [@piggottruanewalsh2010] |
| $\operatorname{Aut}(F_n)$, $n \geq 3$ | no | @ex:catz-gersten |
| mapping class group of a closed surface of genus $g \geq 3$ | no | [@kapovichleeb1996; @bridsonhaefliger1999, Theorem II.7.26] |

::: check chk:catz-groups
1. Let $G$ be a CAT(0) group and $g \in G$ of infinite order. Can $g$ be conjugate to $g^{-1}$? Can it be conjugate to $g^3$?
2. Why is the group $\Gamma$ of @ex:catz-gersten not hyperbolic?
:::
