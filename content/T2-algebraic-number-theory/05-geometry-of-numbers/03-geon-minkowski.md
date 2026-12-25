---
title: Blichfeldt's lemma and Minkowski's theorem
---

## Which sets have a volume

In this chapter volume is the volume $v(S)$ of N2, which is a Riemann integral. A set $S \subseteq \mathbb{R}^n$ *has a volume* when it is bounded and its boundary has content zero (N2, @def:jordan-measurable). We use four rules.

1. If $S$ and $T$ have a volume, then $S \cup T$ and $S \cap T$ have one. If $S$ and $T$ are disjoint, then $v(S \cup T) = v(S) + v(T)$ (N2, @prop:volume-additive). If $S \subseteq T$, then $T \setminus S$ has a volume too, so $v(S) \leq v(T)$.
2. A translation does not change the volume.
3. If $A$ is an invertible matrix, then $v(AS) = \lvert\det A\rvert\,v(S)$ (N2, @thm:linear-change-volume). In particular $v(tS) = t^nv(S)$ for $t > 0$.
4. A bounded convex set has a volume.

Rule 1 holds for unions, intersections and differences because their boundaries lie in the union of the two boundaries. Rule 2 holds because a translation moves boxes to boxes with the same sides. Rule 4 needs a proof. Recall that a set $C$ is [[convex-set|convex]] when it contains the segment between any two of its points.

::: proof
Proof of rule 4. Let $C$ be bounded and convex. For $n = 1$ the set $C$ is empty, a point or an interval. Let $n \geq 2$. If $C$ lies in a hyperplane, then $C$ and its boundary are in a bounded part of the graph of a linear function of $n - 1$ coordinates. So the boundary has content zero (N2, @prop:content-zero-graph). Otherwise $C$ contains $n + 1$ points that do not lie in one hyperplane, and so it contains the simplex that they span. This simplex has interior points. After a translation the ball with center $0$ and radius $\rho > 0$ is in $C$.

Let $\bar C$ be the closure and $C^\circ$ the interior of $C$, and let $\lambda > 1$. We claim that $\lambda^{-1}\bar C \subseteq C^\circ$. Let $x \in \bar C$, and choose $x' \in C$ with $\lvert x - x' \rvert < \frac12(\lambda - 1)\rho$. For a vector $h$ with $\lvert h \rvert < \frac12(1 - \lambda^{-1})\rho$ we have
$$ \lambda^{-1}x + h = \lambda^{-1}x' + (1 - \lambda^{-1})u, \qquad u = \frac{\lambda^{-1}(x - x') + h}{1 - \lambda^{-1}}, \quad \lvert u \rvert < \rho . $$
This is a point of the segment between $x' \in C$ and $u \in C$. So a ball around $\lambda^{-1}x$ is in $C$.

The set $\lambda^{-1}\bar C$ is compact, so it has a positive distance from the complement of $C^\circ$. So the closed cubes of a fine grid that meet it are all in $C^\circ$. Let $W$ be the union of these cubes. Then $\bar C \subseteq \lambda W$, and the boundary of $C$ is in $\lambda W$ but not in $W$. The difference of $\lambda W$ and $W \subseteq \lambda W$ is covered by finitely many boxes with the total volume $v(\lambda W) - v(W) = (\lambda^n - 1)v(W)$. Here $v(W)$ is at most the volume of a fixed box that contains $C$. So the total volume is as small as we want when $\lambda$ is near $1$, and the boundary has content zero.
:::

## Blichfeldt's lemma

::: lemma lem:geon-blichfeldt (Blichfeldt's lemma)
Let $\Lambda$ be a lattice in $\mathbb{R}^n$, and let $S \subseteq \mathbb{R}^n$ be a set that has a volume. Suppose that

1. $v(S) > \operatorname{covol}(\Lambda)$, or
2. $S$ is compact and $v(S) \geq \operatorname{covol}(\Lambda)$.

Then $S$ contains two different points $x$ and $y$ with $x - y \in \Lambda$.
:::

::: proof
1. Let $P$ be the cell of a basis of $\Lambda$. By @eq:geon-tiling, $S$ is the disjoint union of its pieces $S_\lambda = S \cap (\lambda + P)$ for $\lambda \in \Lambda$. The sets $S$ and $P$ are bounded, so only finitely many pieces are not empty. Move each piece into $P$, and let $T_\lambda = S_\lambda - \lambda \subseteq P$ (@fig:geon-blichfeldt). By rules 1 and 2,
$$ \sum_\lambda v(T_\lambda) = \sum_\lambda v(S_\lambda) = v(S) > \operatorname{covol}(\Lambda) = v(P) . $$
If the sets $T_\lambda$ were disjoint, their union would be a subset of $P$ with a larger volume than $P$. So there is a point $p$ in $T_\lambda$ and $T_\mu$ with $\lambda \neq \mu$. The points $x = p + \lambda$ and $y = p + \mu$ are in $S$, and $x - y = \lambda - \mu$ is in $\Lambda$ and is not $0$.
2. For $k \geq 1$ the set $(1 + \frac1k)S$ satisfies condition 1, by rule 3. So there are $x_k, y_k \in S$ with $\lambda_k = (1 + \frac1k)(x_k - y_k) \in \Lambda$ and $\lambda_k \neq 0$. All $\lambda_k$ lie in a bounded set, so they have finitely many values, and one value $\lambda$ occurs for infinitely many $k$. For these $k$ the points $x_k$ have a subsequence with a limit $x \in S$, because $S$ is compact. Then $y_k = x_k - \lambda/(1 + \frac1k)$ tends to $y = x - \lambda$ along the subsequence, and $y \in S$.
:::

::: lean lem:geon-blichfeldt
:::

::: figure fig:geon-blichfeldt {fig=t2-geon-blichfeldt width=0.85}
A disc of area $1.33$ and the lattice $\mathbb{Z}^2$. On the left, the cells cut the disc into pieces. On the right, all pieces are moved into one cell. Their total area is more than $1$, so some of them overlap, in the dark region. A point there comes from two points of the disc whose difference is in $\mathbb{Z}^2$.
:::

## Minkowski's theorem

A set $C$ is *symmetric* when $-x \in C$ for every $x \in C$. A convex symmetric set that is not empty contains $0$, the middle of $x$ and $-x$.

::: theorem thm:geon-minkowski (Minkowski's convex body theorem)
Let $\Lambda$ be a lattice in $\mathbb{R}^n$, and let $C \subseteq \mathbb{R}^n$ be bounded, convex and symmetric with
$$ v(C) > 2^n\operatorname{covol}(\Lambda) . $$
Then $C$ contains a point of $\Lambda$ other than $0$.
:::

::: proof
The set $\frac12C$ has the volume $2^{-n}v(C) > \operatorname{covol}(\Lambda)$. By @lem:geon-blichfeldt there are different $x, y \in \frac12C$ with $x - y \in \Lambda$. The points $2x$ and $2y$ are in $C$. By the symmetry $-2y$ is in $C$. The middle of $2x$ and $-2y$ is $x - y$, and it is in $C$ because $C$ is convex.
:::

::: lean thm:geon-minkowski
:::

This is **Minkowski's convex body theorem**, and the lemma is called **Blichfeldt's lemma**. The set $\frac12C$ is the disc of radius $\rho$ of @sec:geon-opening. A translate of $\frac12C$ around each lattice point is the picture with the overlapping discs. In @fig:geon-minkowski the set is an ellipse.

::: figure fig:geon-minkowski {fig=t2-geon-minkowski width=0.72}
A lattice of covolume $5$ and an ellipse with center $0$ and area $20.4$, slightly more than $4 \cdot 5$. The theorem gives a lattice point in it other than $0$. By the symmetry its negative is there too.
:::

::: corollary cor:geon-compact (Compact bodies)
If $C$ is compact, convex and symmetric, then $v(C) \geq 2^n\operatorname{covol}(\Lambda)$ is sufficient in @thm:geon-minkowski.
:::

::: proof
The set $\frac12C$ is compact, so part 2 of @lem:geon-blichfeldt applies, and the rest of the proof is the same.
:::

::: lean cor:geon-compact
:::

In @exr:geon-compact you deduce the corollary from the theorem itself.

::: pitfall pit:geon-hypotheses (Each hypothesis is needed)
The open square $-1 < x, y < 1$ is convex and symmetric with the area $4 = 2^2\operatorname{covol}(\mathbb{Z}^2)$, and its only point of $\mathbb{Z}^2$ is $0$ (@fig:geon-sharp). So the strict inequality is necessary for a set that is not compact, and the factor $2^n$ cannot be smaller. The rectangle $0.1 \leq x \leq 0.9$, $-100 \leq y \leq 100$ is convex, and its area is $160$. It is not symmetric, and it contains no point of $\mathbb{Z}^2$. A large square around $0$ without small discs around the points of $\mathbb{Z}^2$ other than $0$ is symmetric. It is not convex.
:::

::: figure fig:geon-sharp {fig=t2-geon-sharp width=0.75}
On the left, the open square of side $2$ has the area $4$, and its only point of $\mathbb{Z}^2$ is $0$. All lattice points near it are on the boundary. On the right, the open squares of side $1$ around the points of $\mathbb{Z}^2$ do not overlap, and together they fill the plane up to lines.
:::

::: check chk:geon-minkowski
1. How large must the radius $r$ of a disc with center $0$ be, so that the theorem gives a point of $\mathbb{Z}^2$ other than $0$ in it? Compare with the truth.
2. The segment from $(-10, -10\sqrt2)$ to $(10, 10\sqrt2)$ is convex, symmetric and long. Does it contain a point of $\mathbb{Z}^2$ other than $0$?
3. Let $S$ have a volume larger than $\operatorname{covol}(\Lambda)$. Show that some translate of $S$ contains at least two points of $\Lambda$.
:::
