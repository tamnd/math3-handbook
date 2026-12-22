---
title: Rank 2
---

We now prove that the four pictures are all pictures of rank $2$. We start from two neighbors and let the mirrors produce the rest.

## The theorem

We write $A_1 \times A_1$, $A_2$, $B_2$ and $G_2$ for the root systems $R_2$, $R_3$, $R_4$ and $R_6$ of @ex:rsys-four, and for every root system isomorphic to them.

::: theorem thm:rsys-rank-two (The root systems of rank 2) {lean="none: a classification of the root systems of rank 2; Mathlib does not state it"}
Every root system of rank $2$ is isomorphic to exactly one of $A_1 \times A_1$, $A_2$, $B_2$ and $G_2$. They have $4$, $6$, $8$ and $12$ roots.
:::

::: proof
The numbers of roots are different, so no two of the four are isomorphic. Let $\Phi$ be a root system in a plane $E$.

*The smallest angle.* Since $\Phi$ spans $E$, it contains two roots that are not proportional. Let $\theta$ be the smallest angle between two such roots. If $\alpha$ and $\beta$ form an angle greater than $90^\circ$, then $\alpha$ and $-\beta$ form a smaller one. So $\theta \leq 90^\circ$. By @prop:rsys-pairs, $\theta$ is $90^\circ$, $60^\circ$, $45^\circ$ or $30^\circ$. So $\theta = 180^\circ/m$ with $m \in \{2, 3, 4, 6\}$. Let $\alpha$ and $\beta$ be roots with the angle $\theta$, and let $\alpha$ be the shorter one if the lengths differ. We choose orthonormal coordinates in $E$ such that $\alpha$ has the direction $0$ and $\beta$ has the direction $\theta$.

*All multiples of $\theta$ occur.* Let $\gamma$ and $\delta$ be roots in the directions $(k - 1)\theta$ and $k\theta$. Then $-s_\delta(\gamma)$ is a root. The map $-s_\delta$ is the reflection in the line of $\delta$. So the new root has the direction $(k + 1)\theta$ and the length of $\gamma$. We start with $\alpha$ and $\beta$ and repeat this step. So there is a root in each direction $k\theta$. For even $k$ we have found one with the length of $\alpha$, and for odd $k$ one with the length of $\beta$.

*There are no other roots.* The directions $k\theta$ with $0 \leq k < 2m$ divide the circle into arcs of the angle $\theta$. A root with a direction strictly inside an arc would form an angle smaller than $\theta$ with a root at the end of the arc. This contradicts the choice of $\theta$. By (R2) each direction contains only one root. So $\Phi$ has $2m$ roots, with the directions and lengths that we found.

*The lengths.* For $m = 2$ the linear map with $\alpha \mapsto \varepsilon_1$ and $\beta \mapsto \varepsilon_2$ sends $\Phi = \{\pm\alpha, \pm\beta\}$ to $R_2$, and all pairings are $0$ or $\pm2$ on both sides. So it is an isomorphism. For $m = 3, 4, 6$ the table of @prop:rsys-pairs gives the ratio $1$, $\sqrt2$, $\sqrt3$ of the length of $\beta$ to that of $\alpha$. We multiply by a positive number, so that $\alpha$ has the length $1$. Then $\Phi$ is $R_m$. Scaling keeps the pairings, so $\Phi$ is isomorphic to $R_m$.
:::

::: example ex:rsys-square-run (The second step for $m = 4$)
Start with $\alpha = \varepsilon_1$ and $\beta = \varepsilon_1 + \varepsilon_2$, so $\theta = 45^\circ$. Since $\langle\varepsilon_1, \beta\rangle = 1$, we have $s_\beta(\varepsilon_1) = \varepsilon_1 - \beta = -\varepsilon_2$. The new root is $-s_\beta(\varepsilon_1) = \varepsilon_2$, with the direction $90^\circ$. In the same way $\beta$ and $\varepsilon_2$ give $-s_{\varepsilon_2}(\beta) = -\varepsilon_1 + \varepsilon_2$. The next four steps give
$$ -\varepsilon_1, \quad -\varepsilon_1 - \varepsilon_2, \quad -\varepsilon_2, \quad \varepsilon_1 - \varepsilon_2 . $$
One more step gives $\varepsilon_1$ again, and the circle is closed. Short and long roots alternate, and we have found the eight roots of @fig:rsys-b2.
:::

Where did the proof use the axioms? (R1) gave two roots that are not proportional and a smallest angle. (R2) made the roots in one direction unique. (R3) gave the new roots. (R4) entered only through the table, and it limits $m$ to four values.

What remains without (R4)? The reflections still give a root in each direction $k\theta$, and by the choice of $\theta$ there is none between them. Since $-\alpha$ has the direction $180^\circ$, we get $\theta = 180^\circ/m$ for some integer $m \geq 2$. Every such $m$ occurs. Take the $2m$ vectors of length $1$ with the directions $k \cdot 180^\circ/m$. They satisfy (R1) and (R2), and also (R3) by the computation in @ex:rsys-four, since all lengths are equal. For $m = 5$ they point to the corners of a regular pentagon and to the opposite points. Two neighbors form the angle $36^\circ$, and $2\cos36^\circ = 1.618\ldots$ is not an integer. So (R4) excludes this set.

@fig:rsys-g2 shows the largest system. The six short roots form a hexagon as in $A_2$, and so do the six long roots. The second hexagon is larger by the factor $\sqrt3$ and turned by $30^\circ$.

::: figure fig:rsys-g2 {fig=a9-rsys-g2 width=0.62}
The twelve roots of $G_2$ on two hexagons, with the roots $\alpha_1$ (short) and $\alpha_2$ (long) of @ex:rsys-g2-coordinates, which are simple in the sense of Section 7.5. The corners of the outer hexagon are the long roots, and the corners of the inner one are the short roots.
:::

::: example ex:rsys-g2-coordinates ($G_2$ in three coordinates)
In the plane $x_1 + x_2 + x_3 = 0$ of $\mathbb{R}^3$ take the six vectors $\varepsilon_i - \varepsilon_j$ with $i \neq j$, and the six vectors $\pm(2\varepsilon_i - \varepsilon_j - \varepsilon_k)$ with $\{i, j, k\} = \{1, 2, 3\}$. The first six have $(\alpha, \alpha) = 2$, and the others have $4 + 1 + 1 = 6$. So the ratio of the lengths is $\sqrt3$.

Why is this the system $R_6$? The first six vectors are the hexagon of $A_2$. For the others we write
$$ 2\varepsilon_i - \varepsilon_j - \varepsilon_k = (\varepsilon_i - \varepsilon_j) + (\varepsilon_i - \varepsilon_k) . $$
The two terms have the inner product $1$, so their angle is $60^\circ$ and they are neighbors in the hexagon. Their sum lies in the middle between them, and it is longer by the factor $\sqrt3$. With the negatives this fills all six gaps, so the set is $R_6$ up to a turn and a scale.

For $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = -2\varepsilon_1 + \varepsilon_2 + \varepsilon_3$ we get
$$ \langle\alpha_1, \alpha_2\rangle = \frac{2 \cdot (-3)}{6} = -1, \qquad \langle\alpha_2, \alpha_1\rangle = \frac{2 \cdot (-3)}{2} = -3 . $$
So $\alpha_1$ is short, $\alpha_2$ is long, and the angle is $150^\circ$. All coordinates are integers, and this helps a computer.
:::

::: pitfall pit:rsys-g2-two-hexagons
The short roots of $G_2$ form a root system $A_2$, and so do the long roots. But $G_2$ is not made of two independent parts. A short and a long root have the angle $30^\circ$, $90^\circ$ or $150^\circ$, so many of them are not orthogonal.
:::

## The same picture from different algebras

With the theorem we can compare root systems by counting. The roots of $\mathfrak{so}_5$ and of $\mathfrak{sp}_4$ both form a root system of rank $2$ with eight roots. So they are isomorphic, without any choice of a map. Chapter 9 shows that two semisimple algebras over $\mathbb{C}$ with isomorphic root systems are isomorphic. The proof there uses Serre's theorem, which Chapter 9 states without proof.

The dual of a root system of rank $2$ has the same number of roots. So each of the four is isomorphic to its dual. In $B_2$ and $G_2$ the long roots have the short coroots.

::: check chk:rsys-rank-two
1. A root system of rank $2$ contains two roots with the angle $135^\circ$. Which one is it?
2. In which root systems of rank $2$ are there two orthogonal roots?
3. A semisimple Lie algebra over $\mathbb{C}$ has a maximal toral subalgebra of dimension $2$. What are the possible dimensions of the algebra?
:::
