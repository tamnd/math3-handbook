---
title: The group over other fields
---

The group law uses only the field operations, so every field gives a group. This section looks at the real numbers, the complex numbers and the finite fields.

## Larger fields give larger groups

Let $K \subset L$ be fields and let $E$ be an elliptic curve over $K$. Then $E$ is an elliptic curve over $L$, with the same $\Delta \neq 0$, and $E(K) \subset E(L)$. The formulas of @prop:glaw-formulas give the same answer in $K$ and in $L$, so $E(K)$ is a subgroup of $E(L)$.

For a curve over $\mathbb{Q}$ this gives $E(\mathbb{Q}) \subset E(\mathbb{R}) \subset E(\mathbb{C})$, and over $\mathbb{F}_p$ it gives $E(\mathbb{F}_p) \subset E(\mathbb{F}_{p^n})$.

## The real points

Let $E$ be $y^2 = x^3 + ax + b$ with $a, b \in \mathbb{R}$ and $\Delta \neq 0$, and put $f(x) = x^3 + ax + b$. A real point needs $f(x) \geq 0$, and the sign of $\Delta = 16\operatorname{disc}(f)$ counts the real roots of $f$.

- If $\Delta < 0$, then $f$ has one real root $e$, and the real points form one curve over $[e, \infty)$.
- If $\Delta > 0$, then $f$ has real roots $e_1 < e_2 < e_3$, and the real points form an oval over $[e_1, e_2]$ and a branch over $[e_3, \infty)$.

In the projective plane the branch and $O$ make a closed curve, so $E(\mathbb{R})$ is one closed curve or two (@fig:glaw-real). Write $E^0(\mathbb{R})$ for the piece that contains $O$.

::: proposition prop:glaw-real-components (The real points)
Let $E$ be $y^2 = x^3 + ax + b$ over $\mathbb{R}$. Then $E^0(\mathbb{R})$ is a subgroup of $E(\mathbb{R})$. If $\Delta < 0$, it is all of $E(\mathbb{R})$. If $\Delta > 0$, it has index 2, and the oval is its other coset.
:::

::: proof
For $\Delta < 0$ there is nothing to prove, so let $\Delta > 0$. The main step is that a real line meets the oval in 0 or 2 points, counted with multiplicity.

This is clear for vertical lines and for the line at infinity. A line $y = mx + c$ meets $E$ where $g(x) = f(x) - (mx + c)^2$ vanishes. Pick $\xi$ with $e_2 < \xi < e_3$. Then $g(\xi) \leq f(\xi) < 0$, while $g(x) > 0$ for large $x$. So $g$ has an odd number of roots in $(\xi, \infty)$, and these are the points on the branch. The other real roots, 1 or 3 minus an odd number of them, are the points on the oval.

Now let $P, Q \in E^0(\mathbb{R})$. The line through them meets the oval in 0 or 2 points, so $P * Q$ is not on it. A reflection keeps each piece, so $P + Q$ and $-P$ lie in $E^0(\mathbb{R})$.

Let $P$ be on the oval and $Q \in E^0(\mathbb{R})$. The line through them meets the oval at $P$, so also at $P * Q$, and $P + Q$ is on the oval. Conversely, for $P'$ on the oval the line through $P$ and $P'$ has its third point in $E^0(\mathbb{R})$, so $P + P' \in E^0(\mathbb{R})$. With $P' = P$ this gives $2P \in E^0(\mathbb{R})$, so $P' - P \in E^0(\mathbb{R})$, and the index is 2.
:::

More is true: $E^0(\mathbb{R})$ is isomorphic to the circle group $\mathbb{R}/\mathbb{Z}$, and so
$$ E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \quad (\Delta < 0) , \qquad E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z} \quad (\Delta > 0) . $$
The proof goes through the complex points, whose lattice is mapped to itself by complex conjugation; @exr:glaw-real-circles fills it in.

::: figure fig:glaw-real {fig=t4-glaw-real width=0.95}
Top: the real points of $y^2 = x^3 - 2$, with $\Delta < 0$, form one piece, and the group is a circle. Bottom: the real points of $y^2 = x^3 - x$, with $\Delta > 0$, form the branch $E^0(\mathbb{R})$ through $O$ and an oval, and the group is two circles. On the right each group is drawn as circles, with $O$ marked and the 2-torsion points shown.
:::

A finite subgroup of $E(\mathbb{Q})$ lies in $E(\mathbb{R})$, so it is cyclic or the product of $\mathbb{Z}/2\mathbb{Z}$ with a cyclic group. For $y^2 = x^3 - x$ the rational points $O$, $(0, 0)$, $(\pm 1, 0)$ form $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.

## The complex points

Over $\mathbb{C}$, with $Y = 2y$ the curve becomes $Y^2 = 4x^3 - g_2x - g_3$ with $g_2^3 - 27g_3^2 = \Delta \neq 0$. By @thm:ell-uniformization there is a lattice $\Lambda$ with these invariants, and $\Phi(z) = (\wp(z), \wp'(z))$ is an isomorphism of groups onto the curve (@prop:ell-torus-curve, @eq:ell-group-law). So
$$ E(\mathbb{C}) \cong \mathbb{C}/\Lambda \cong \mathbb{R}/\mathbb{Z} \times \mathbb{R}/\mathbb{Z} . $$
So its points of order dividing $n$ form a group $\mathbb{Z}/n\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$, as Chapter 8 shows in detail.

## The points over a finite field

Over $\mathbb{F}_p$ there are $p$ values of $x$, each with at most two values of $y$, so $E(\mathbb{F}_p)$ is a finite abelian group with at most $2p + 1$ elements. It is a product of cyclic groups (@thm:fab-structure), and Chapter 6 shows that two factors suffice.

::: example ex:glaw-f5-points (The nine points over the field with five elements)
Over $\mathbb{F}_5$ take $y^2 = x^3 + x + 1$, an elliptic curve by @ex:glaw-delta-f5. The squares in $\mathbb{F}_5$ are $0$, $1 = (\pm 1)^2$ and $4 = (\pm 2)^2$.

| $x$ | 0 | 1 | 2 | 3 | 4 |
|:---|---:|---:|---:|---:|---:|
| $x^3 + x + 1$ | 1 | 3 | 1 | 1 | 4 |
| $y$ | $1, 4$ | none | $1, 4$ | $1, 4$ | $2, 3$ |

So there are eight affine points, and with $O$ the group has 9 elements.
:::

A group of order 9 is $\mathbb{Z}/9\mathbb{Z}$ or $\mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$. The tangent at $P = (0, 1)$ has slope $1/2 = 3$ in $\mathbb{F}_5$, so $x_3 = 9 \equiv 4$ and $y_3 = -13 \equiv 2$. Continuing,
$$ P = (0, 1), \; 2P = (4, 2), \; 3P = (2, 1), \; 4P = (3, 4), \; 5P = (3, 1), $$
$$ 6P = (2, 4), \; 7P = (4, 3), \; 8P = (0, 4), \; 9P = O . $$

::: proposition prop:glaw-f5-cyclic (A cyclic group of order nine)
The group of $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ is cyclic of order 9, generated by $(0, 1)$.
:::

::: proof
The list shows $3P \neq O$ and $9P = O$, so $P$ has order 9.
:::

The line through $P$ and $2P$ is $y = 4x + 1$. Of its five points in $\mathbb{F}_5^2$, three lie on the curve: $P$, $2P$ and $(2, 4) = 6P$. So $P + 2P = -6P = 3P$. In the grid of residues the line leaves the top edge and comes back at the bottom (@fig:glaw-fp-grid).

::: figure fig:glaw-fp-grid {fig=t4-glaw-fp-grid width=0.7}
The nine points of $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ in the 5 by 5 grid of residues, labelled by the multiples of $P = (0, 1)$. The line $y = 4x + 1$ through $P$ and $2P$ wraps around the grid, and its third point on the curve is $6P = (2, 4)$.
:::

The test file of `ellcurve` checks that there are nine points and that all sums lie on the curve. It also compares the multiples of $(0, 1)$ with a list up to $9P = O$. Chapter 7 uses the groups $E(\mathbb{F}_p)$ for cryptography and for factoring.

::: check chk:glaw-fields
1. How many components does $E(\mathbb{R})$ have for $y^2 = x^3 + 1$?
2. Over $\mathbb{F}_5$, compute $P + 8P$ for $P = (0, 1)$ on $y^2 = x^3 + x + 1$ without the formulas.
3. Why does a curve over $\mathbb{F}_p$ have at most $2p + 1$ points?
:::
