---
title: What comes next
---

Many rings arise from a field by several skew polynomial extensions in a row. Quantum matrices are the next example after the quantum plane.

## Iterated extensions

An iterated skew polynomial ring is a ring
$$ R[x_1; \sigma_1, \delta_1][x_2; \sigma_2, \delta_2] \cdots [x_n; \sigma_n, \delta_n] , $$
where each $\sigma_j$ is an endomorphism and each $\delta_j$ a $\sigma_j$-derivation of the ring built before $x_j$. The Weyl algebra $A_n$ is one by @eq:skpl-weyl-iterated, with $2n$ variables over $k$. If $R$ is a Noetherian domain and every $\sigma_j$ is an automorphism, then the ring is a Noetherian domain, by @prop:skpl-domain and @thm:skpl-hilbert in each step.

For a field $k$ and nonzero $q_{ij} \in k$ with $i < j$, the quantum affine space has generators $x_1, \dots, x_n$ and the relations $x_j x_i = q_{ij} x_i x_j$ for $i < j$. It is an iterated extension
$$ k[x_1][x_2; \sigma_2] \cdots [x_n; \sigma_n] , \qquad \sigma_j(x_i) = q_{ij} \, x_i \quad (i < j) . $$
Each $\sigma_j$ exists by the presentation of the ring before $x_j$, since it multiplies both sides of each relation by the same nonzero scalar, and its inverse uses the $q_{ij}^{-1}$. For $n = 2$ this is the quantum plane.

## Quantum matrices

Manin [@manin1987] studies the quantum plane with $x y = q^{-1} y x$, which is our rule $y x = q x y$. He also defines quantum $2 \times 2$ matrices. Their algebra has generators $a, b, c, d$ and six relations: $b c = c b$, $a d - d a = (q^{-1} - q) \, b c$, and
$$ a b = q^{-1} b a , \quad a c = q^{-1} c a , \quad b d = q^{-1} d b , \quad c d = q^{-1} d c . $$
Let $a, b, c, d$ commute with $x$ and $y$, and let $q^2 \neq -1$. Then the relations hold exactly when both pairs $(a x + b y, c x + d y)$ and $(a x + c y, b x + d y)$ satisfy the rule of the quantum plane [@manin1987, Proposition 4]. Manin inverts the quantum determinant $a d - q^{-1} b c$ to get the quantum group $GL_q(2)$, and sets it equal to $1$ to get $SL_q(2)$. Volume A29 studies the graded algebras among these rings. Chapter 10 measures the growth of such rings by the Gelfand-Kirillov dimension.

::: check chk:skpl-next

1. Write the quantum affine space with $n = 3$ and all $q_{ij} = -1$ as an iterated extension, and give $\sigma_3$.
2. Show that for $q = 1$ the six relations of the quantum matrices say that $a, b, c, d$ commute.
:::
