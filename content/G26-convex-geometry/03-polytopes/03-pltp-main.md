---
title: The Minkowski-Weyl theorem
---

## Cones and polars

A convex cone is a nonempty set $C$ with $\lambda x + \mu y \in C$ for all $x, y \in C$ and $\lambda, \mu \ge 0$. For a finite set $W$ the cone $\operatorname{pos} W$ of all combinations of points of $W$ with coefficients $\ge 0$ is such a cone, with $\operatorname{pos} \emptyset = \{0\}$ (@cor:cvxh-caratheodory-cone). We call a cone of this form *finitely generated*.

::: definition def:pltp-polyhedral-cone (Polyhedral cone and polar) {lean="none: Mathlib has the dual of a finite set as PointedCone.DualFG, and LinearMap.polar uses the absolute value of the pairing"}
A **polyhedral cone** is a set $\{ x \in \mathbb{R}^n : \langle a_i, x \rangle \le 0 \text{ for } i = 1, \dots, m \}$ with $m \ge 0$. The *polar* of a set $K \subseteq \mathbb{R}^n$ is
$$ K^\circ = \{ y \in \mathbb{R}^n : \langle x, y \rangle \le 1 \text{ for all } x \in K \} . $$
:::

If $K$ is a cone, then $K^\circ = \{ y : \langle x, y \rangle \le 0 \text{ for all } x \in K \}$. Indeed, if $\langle x, y \rangle > 0$ for some $x \in K$, then $\langle tx, y \rangle > 1$ for a large $t$, and $tx \in K$. In the plane, the cone $\operatorname{pos}\{(1, 0), (1, 2)\}$ is the polyhedral cone of the rows $-x_2 \le 0$ and $x_2 - 2x_1 \le 0$. Its polar is the polyhedral cone $\{ y : y_1 \le 0, \ y_1 + 2y_2 \le 0 \}$, and this is $\operatorname{pos}\{(0, -1), (-2, 1)\}$. The generators of the polar are the normals of the rows of the cone.

## Cones

::: theorem thm:pltp-cone (Minkowski-Weyl theorem for cones) {lean="none: Mathlib has PointedCone.DualFG and no lemma that a finitely generated cone is DualFG"}
A set $C \subseteq \mathbb{R}^n$ is a finitely generated cone if and only if it is a polyhedral cone.
:::

The plan of the proof:

1. A finitely generated cone is a linear image of an orthant, so elimination gives its rows.
2. The polar of $\operatorname{pos} W$ is the polyhedral cone with the rows $\langle w, y \rangle \le 0$, $w \in W$.
3. A finitely generated cone $E$ has $E^{\circ\circ} = E$, by separation.
4. A polyhedral cone is the polar of a finitely generated cone, which is the polar of another one, and step 3 ends the proof.

::: proof
*Step 1.* Let $W = \{w_1, \dots, w_k\}$. If $k = 0$, then $\operatorname{pos} W = \{0\}$, the polyhedral cone of the rows $\pm \langle e_i, x \rangle \le 0$. Let $k \ge 1$, and let $M$ be the $n \times k$ matrix with the columns $w_j$. Then $\operatorname{pos} W$ is the image under $M$ of the orthant $\{ \lambda \in \mathbb{R}^k : -\lambda_j \le 0 \}$. By @cor:pltp-image, $\operatorname{pos} W = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ for some $a_i$ and $b_i$. Since $0 \in \operatorname{pos} W$, each $b_i \ge 0$. If $x \in \operatorname{pos} W$, then $tx \in \operatorname{pos} W$ for all $t > 0$, so $t \langle a_i, x \rangle \le b_i$ for all $t > 0$, and $\langle a_i, x \rangle \le 0$. So $\operatorname{pos} W = \{ x : \langle a_i, x \rangle \le 0 \text{ for all } i \}$.

*Step 2.* Since $W \subseteq \operatorname{pos} W$, each $y \in (\operatorname{pos} W)^\circ$ has $\langle w, y \rangle \le 0$ for $w \in W$. Conversely, if $\langle w_j, y \rangle \le 0$ for all $j$, then $\langle \sum_j \lambda_j w_j, y \rangle \le 0$ for all $\lambda_j \ge 0$.

*Step 3.* Let $E$ be finitely generated. For $x \in E$ and $y \in E^\circ$ we have $\langle x, y \rangle \le 0$, so $E \subseteq E^{\circ\circ}$. Let $z \notin E$. By step 1, $E$ is closed, and it is convex and nonempty. By @thm:cvxh-separation there is a vector $u$ with $\sup_{x \in E} \langle x, u \rangle < \langle z, u \rangle$. Since $E$ is a cone, this supremum is $0$, so $u \in E^\circ$ and $\langle z, u \rangle > 0$. So $z \notin E^{\circ\circ}$.

*Step 4.* Let $C = \{ x : \langle a_i, x \rangle \le 0, \ i = 1, \dots, m \}$ and $D = \operatorname{pos}\{a_1, \dots, a_m\}$. By step 2, $C = D^\circ$. By step 1, $D = \{ y : \langle w_j, y \rangle \le 0, \ j = 1, \dots, k \}$ for some vectors $w_j$. Let $E = \operatorname{pos}\{w_1, \dots, w_k\}$. By step 2, $E^\circ = D$, so $C = D^\circ = E^{\circ\circ} = E$ by step 3. For $m = 0$ this gives $C = \mathbb{R}^n$, which is $\operatorname{pos}\{\pm e_1, \dots, \pm e_n\}$.
:::

::: corollary cor:pltp-farkas (Farkas' lemma) {lean="none: Mathlib has a form for closed cones as ProperCone.hyperplane_separation_point"}
Let $a_1, \dots, a_m, b \in \mathbb{R}^n$. Then exactly one of the following holds:

1. $b = \sum_i \lambda_i a_i$ for some $\lambda_1, \dots, \lambda_m \ge 0$;
2. there is a $y \in \mathbb{R}^n$ with $\langle a_i, y \rangle \le 0$ for all $i$ and $\langle b, y \rangle > 0$.
:::

::: proof
If both hold, then $\langle b, y \rangle = \sum_i \lambda_i \langle a_i, y \rangle \le 0$, which is false. Let $D = \operatorname{pos}\{a_1, \dots, a_m\}$, and let part 1 fail, so $b \notin D$. By step 3 of the last proof, $b \notin D^{\circ\circ}$, so some $y \in D^\circ$ has $\langle b, y \rangle > 0$. By step 2, $y \in D^\circ$ means $\langle a_i, y \rangle \le 0$ for all $i$.
:::

For example, $b = (0, 1)$ is not in $\operatorname{pos}\{(1, 0), (1, 2)\}$. The vector $y = (-2, 1)$ shows this, since $\langle (1, 0), y \rangle = -2$, $\langle (1, 2), y \rangle = 0$ and $\langle b, y \rangle = 1$.

## Polyhedra

Take the polyhedron $P = \{ x \in \mathbb{R}^2 : x_1 \ge 0, \ x_2 \ge 0, \ x_1 + x_2 \ge 1 \}$. Add a coordinate $t$ and form the cone $\hat C$ of the rows
$$ -x_1 \le 0 , \quad -x_2 \le 0 , \quad t - x_1 - x_2 \le 0 , \quad -t \le 0 . $$
Then $x \in P$ if and only if $(x, 1) \in \hat C$. Our program finds the generators $(0, 1, 1)$ and $(1, 0, 1)$ at height $t = 1$ and $(1, 0, 0)$ and $(0, 1, 0)$ at height $0$. The theorem below reads off $P = \operatorname{conv}\{(0, 1), (1, 0)\} + \operatorname{pos}\{e_1, e_2\}$.

::: theorem thm:pltp-main (Minkowski-Weyl theorem) {lean="none: Mathlib does not have the theorem of Minkowski and Weyl"}

1. A nonempty set $P \subseteq \mathbb{R}^n$ is an H-polyhedron if and only if $P = \operatorname{conv} V + \operatorname{pos} W$ for finite sets $V$ and $W$ with $V \ne \emptyset$.
2. A set is a V-polytope if and only if it is an H-polytope.
:::

::: proof
Let $P = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ be nonempty. The cone
$$ \hat C = \{ (x, t) \in \mathbb{R}^n \times \mathbb{R} : \langle a_i, x \rangle - b_i t \le 0 \text{ for all } i, \ -t \le 0 \} $$
is polyhedral, and $x \in P$ if and only if $(x, 1) \in \hat C$. By @thm:pltp-cone, $\hat C = \operatorname{pos}\{(z_1, s_1), \dots, (z_k, s_k)\}$, and $s_j \ge 0$ for each $j$. Let $V$ be the set of the points $z_j / s_j$ with $s_j > 0$, and $W$ the set of the $z_j$ with $s_j = 0$. Each point $z_j / s_j$ lies in $P$, since $(z_j / s_j, 1) \in \hat C$. Each $w \in W$ has $\langle a_i, w \rangle \le 0$ for all $i$.

Let $x \in P$, and write $(x, 1) = \sum_j \mu_j (z_j, s_j)$ with $\mu_j \ge 0$. Then $\sum_{s_j > 0} \mu_j s_j = 1$, so some $s_j$ is positive and $V \ne \emptyset$. Also
$$ x = \sum_{s_j > 0} \mu_j s_j \cdot \frac{z_j}{s_j} + \sum_{s_j = 0} \mu_j z_j \in \operatorname{conv} V + \operatorname{pos} W . $$
Conversely, let $v = \sum_j \lambda_j v_j$ be a convex combination of points of $V$ and $w \in \operatorname{pos} W$. Then $\langle a_i, v + w \rangle \le \sum_j \lambda_j b_i + 0 = b_i$, so $v + w \in P$.

For the other direction of part 1, let $V = \{v_1, \dots, v_k\} \ne \emptyset$ and $W = \{w_1, \dots, w_l\}$. By @thm:pltp-cone the cone $\operatorname{pos}\{(v_1, 1), \dots, (v_k, 1), (w_1, 0), \dots, (w_l, 0)\}$ has the form $\{ (x, t) : \langle a_i, x \rangle + c_i t \le 0, \ i = 1, \dots, m \}$. A point $(x, 1)$ lies in this cone if and only if $x = \sum_j \lambda_j v_j + \sum_{r=1}^{l} \mu_r w_r$ with $\lambda_j, \mu_r \ge 0$ and $\sum_j \lambda_j = 1$. So $\operatorname{conv} V + \operatorname{pos} W = \{ x : \langle a_i, x \rangle \le -c_i \text{ for all } i \}$.

For part 2, both kinds of sets include $\emptyset$. A nonempty V-polytope $\operatorname{conv} V$ is an H-polyhedron by part 1 with $W = \emptyset$, and it is bounded. Conversely, let $P$ be a nonempty H-polytope, and write $P = \operatorname{conv} V + \operatorname{pos} W$ by part 1. If $w \in W$ and $w \ne 0$, then $v + tw \in P$ for $v \in V$ and all $t \ge 0$, and $P$ is not bounded. So $\operatorname{pos} W = \{0\}$ and $P = \operatorname{conv} V$.
:::

## What the theorem gives

::: corollary cor:pltp-operations (Operations on polytopes) {lean="none: Mathlib does not have the theorem of Minkowski and Weyl"}
Let $P \subseteq \mathbb{R}^n$ and $Q \subseteq \mathbb{R}^k$ be polytopes. Then $P \cap P'$ for a polytope $P' \subseteq \mathbb{R}^n$, $P \cap L$ for an affine subspace $L$, the image $MP + c$ for a $k \times n$ matrix $M$ and $c \in \mathbb{R}^k$, the sum $P + P'$ and the product $P \times Q$ are polytopes.
:::

::: proof
For $P \cap P'$ join the two lists of rows. The set is bounded, so it is an H-polytope. An affine subspace $L = \{ x : Bx = d \}$ has the rows $Bx \le d$ and $-Bx \le -d$, so $P \cap L$ is an H-polytope too. A linear map keeps convex combinations, so $M \operatorname{conv} V + c = \operatorname{conv}(MV + c)$. For the sum let $P = \operatorname{conv} V$ and $P' = \operatorname{conv} V'$. Then $V + V' \subseteq P + P'$, and $P + P'$ is convex, so $\operatorname{conv}(V + V') \subseteq P + P'$. Conversely, $\sum_i \lambda_i v_i + \sum_j \mu_j v'_j = \sum_{i, j} \lambda_i \mu_j (v_i + v'_j)$. For $P \times Q$ use the rows of $P$ in the first $n$ coordinates and the rows of $Q$ in the last $k$ coordinates. The product is bounded.
:::

::: check chk:pltp-main

1. Find two generators of the cone $\{ x \in \mathbb{R}^2 : x_1 - x_2 \le 0, \ -x_1 - x_2 \le 0 \}$.
2. Use @cor:pltp-farkas to show that $(1, 1)$ is not in $\operatorname{pos}\{(1, 0), (2, -1)\}$.
3. Write the half-strip $\{ x : 0 \le x_1 \le 1, \ x_2 \ge 0 \}$ as $\operatorname{conv} V + \operatorname{pos} W$.
:::
