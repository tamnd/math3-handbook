---
title: Fixed points
---

A finite group of isometries of the plane has a fixed point, for example the mean of an orbit. In a manifold there is no addition of points, but there is a smallest ball.

::: proposition prop:chad-ball (The smallest ball)
Let $A \subseteq H$ be bounded and not empty. For $z \in H$ let $F(z) = \sup_{a \in A} d(z, a)^2$, and let $r \ge 0$ with $r^2 = \inf F$. There is exactly one point $c \in H$ with $F(c) = r^2$. For all $z \in H$
$$ F(z) \ge r^2 + d(z, c)^2 . $$ {#eq:chad-centre}
:::

So the closed ball around $c$ with radius $r$ contains $A$, and no other ball with radius at most $r$ does. We call $c$ the *centre* of $A$. This chapter uses only this centre. Chapter 11 studies another one, the point with the least mean of the squared distances. The two points differ in general (@exr:chad-finite-motions).

::: proof
The function $\sqrt{F}$ is finite, and $|\sqrt{F(z)} - \sqrt{F(w)}| \le d(z, w)$. So $F$ is continuous. Let $z, w \in H$ have the middle $m$. For each $a \in A$ we use @eq:chad-cat0 with $t = \frac{1}{2}$, and then take the supremum:
$$ r^2 \le F(m) \le \tfrac{1}{2} F(z) + \tfrac{1}{2} F(w) - \tfrac{1}{4} d(z, w)^2 . $$
Let $F(z_i) \to r^2$. Then $d(z_i, z_j)^2 \le 2(F(z_i) - r^2) + 2(F(z_j) - r^2)$, so $(z_i)$ is a Cauchy sequence. Its limit $c$ has $F(c) = r^2$. The same inequality shows that $c$ is unique. Now let $c_z$ be the geodesic from $c$ to $z$. In the same way, for $0 < t < 1$,
$$ r^2 \le F(c_z(t)) \le (1 - t) r^2 + t F(z) - t(1 - t) \, d(c, z)^2 . $$
Subtract $(1 - t)r^2$, divide by $t$, and let $t \to 0$.
:::

In @fig:chad-centre three points of $A$ fix the ball.

::: figure fig:chad-centre {fig=g8-chad-centre width=1.0}
(a) Five points of $\mathbb{H}^2$, the smallest ball that contains them, and its centre $c$. Three of the points lie on the boundary. The path shows the first $40$ steps of the farthest point rule of Section 8.9. (b) The distance $d(c_i, c)$ for this rule and the bound $r/\sqrt{i}$, with $r = 1.797$. Both scales are logarithmic.
:::

::: theorem thm:chad-cartan-fixed-point (Cartan's fixed point theorem)
Let a group $G$ act on a Hadamard manifold $H$ by isometries, and let one orbit of $G$ be bounded. Then there is a point $c \in H$ with $gc = c$ for all $g \in G$. In particular this holds if $G$ is compact and acts continuously.
:::

::: proof
Let $A = Gx$ be a bounded orbit, with centre $c$. For $g \in G$ we have $gA = A$. The isometry $g$ takes the smallest ball of $A$ to the smallest ball of $gA = A$. This ball is unique, so $gc = c$. If $G$ is compact and acts continuously, the orbit $Gx$ is the image of $G$ under $g \mapsto gx$. So it is compact, and hence bounded.
:::

This is **Cartan's fixed point theorem**.

::: corollary cor:chad-torsion-free (No finite order)
Let $M$ be complete and connected with $K \le 0$. Each element of $\pi_1(M)$ except $1$ has infinite order.
:::

::: proof
The group $\pi_1(M)$ acts on the universal cover, a Hadamard manifold, by deck transformations, which are isometries. An element of finite order generates a finite group. This group has a fixed point by @thm:chad-cartan-fixed-point. But a deck transformation with a fixed point is the identity.
:::

::: example ex:chad-compact-subgroups (Compact groups of matrices)
Let $G \subset \mathrm{SL}(2, \mathbb{R})$ be a compact subgroup. It acts on the upper half plane $\mathbb{H}^2$ by $z \mapsto \frac{az + b}{cz + d}$, by isometries. So there is a point $z_0$ that $G$ fixes. Choose $h \in \mathrm{SL}(2, \mathbb{R})$ with $h z_0 = i$. Then $hGh^{-1}$ fixes $i$, and the matrices that fix $i$ are those of $\mathrm{SO}(2)$. So each compact subgroup of $\mathrm{SL}(2, \mathbb{R})$ is conjugate to a subgroup of $\mathrm{SO}(2)$. Chapter 11 does this for $\mathrm{SL}(n, \mathbb{R})$.
:::

::: pitfall pit:chad-sphere-fixed (Positive curvature)
On $S^n$ the group with the two elements $\mathrm{id}$ and $-\mathrm{id}$ has no fixed point. The proof fails at the smallest ball. A set of two antipodal points has the radius $\frac{\pi}{2}$, and each point of the sphere $S^{n-1}$ between them is a centre.
:::

::: check chk:chad-fixed
1. What are the centre and the radius of a set of two points $x, y \in H$?
2. The group $\mathbb{Z}$ acts on $\mathbb{R}$ by translations. Which hypothesis of @thm:chad-cartan-fixed-point fails?
3. Can $\mathbb{R}P^3$ minus a point have a complete metric with $K \le 0$?
:::
