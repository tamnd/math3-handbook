---
title: Exercises
---

::: exercise exr:scc-volume {level=1}
Find the volumes of $L(p, q)$ and $\mathbb{R}P^3$ with $K = 1$. Which volume does $SO(3)$ have if the metric is scaled so that the rotation by $\theta \le \pi$ has the distance $\theta$ from $1$? What is $K$ then?
:::

::: exercise exr:scc-area {level=1}
1. Find the area of a closed oriented surface of genus $g \ge 2$ with $K = -1$, and with $K = k < 0$.
2. A closed hyperbolic surface with $K = -1$ is cut into $N$ triangles with all angles $\frac{\pi}{7}$. Find $N$ for genus $3$.
:::

::: exercise exr:scc-seven {level=1}
Which of the lens spaces $L(7, 1), \dots, L(7, 6)$ are isometric? How many different ones are there?
:::

::: exercise exr:scc-spherical-triangle {level=1}
1. Show with @eq:scc-angle-law that the angle sum of a triangle in $S^2$ is greater than $\pi$.
2. A triangle in $S^2$ has three angles of $120°$. Find its area and its side. How many such triangles fill the sphere?
:::

::: exercise exr:scc-hyperboloid {level=2}
Prove @eq:scc-side-law for $k = -1$ with the hyperboloid model.
:::

::: exercise exr:scc-orientable {level=2}
Show that each spherical space form of odd dimension is orientable.
:::

::: exercise exr:scc-rpn {level=2}
Show that the isometry group of $\mathbb{R}P^n$, $n \ge 2$, is $O(n+1)/\{1, -1\}$, and that it is isomorphic to $SO(n+1)$ for even $n$.
:::

::: exercise exr:scc-even-order {level=2}
Let a finite group $G$ act freely and continuously on a space $X$ as in @prop:lef-free-action.

1. Show that $|G|$ divides $\chi(X)$. Use that $\frac{1}{|G|}\sum_{g \in G} \operatorname{tr}(g)$ is the dimension of the space of fixed vectors, for each representation of $G$.
2. What follows for $S^n$ and for $S^n \times S^n$ with even $n$? Which part of @thm:scc-even does not follow?
3. Find a group of order $4$ that acts freely by isometries on $S^2 \times S^2$.
:::

::: exercise exr:scc-klein-group {level=2}
Let $\Gamma = \langle \alpha, \beta \rangle$ be the group of $K_{a,b}$ in @eq:scc-klein.

1. Show that $\alpha\beta\alpha^{-1} = \beta^{-1}$, and that each element is $\beta^l\alpha^m$ for exactly one pair of integers $l$, $m$.
2. Show that $\langle \alpha^2, \beta \rangle \cong \mathbb{Z}^2$ has index $2$.
3. Which surface is $\mathbb{R}^2/\langle \alpha, \beta^2 \rangle$? Does the Klein bottle cover itself with two sheets?
:::

::: exercise exr:scc-quaternion {level=3}
Let $Q_8$ act on $S^3$ by multiplication from the left, and let $M = S^3/Q_8$.

1. Find $\mathrm{vol}(M)$ and $H_1(M)$, and show that the isometries of $M$ act transitively.
2. Show that the isometry group of $M$ is isomorphic to $S_3 \times SO(3)$. You may use that each element of $O(4)$ is $x \mapsto pxq^{-1}$ or $x \mapsto p\bar{x}q^{-1}$ with unit quaternions $p$, $q$.
:::

::: exercise exr:scc-noncompact {level=3}
Let $M$ be a complete connected flat surface that is not compact. Show that $M$ is the plane, a cylinder $\mathbb{R}^2/\langle (x, y) \mapsto (x + c, y) \rangle$ or a Möbius band $\mathbb{R}^2/\langle (x, y) \mapsto (x + c, -y) \rangle$. Show that a point or a closed geodesic of $M$ is a deformation retract of $M$.
:::

::: exercise exr:scc-hw-homology {level=3}
Show that $H_1$ of the Hantzsche-Wendt manifold is $(\mathbb{Z}/4)^2$.
:::

::: exercise exr:scc-opposite {level=3}
Glue the opposite sides of a regular polygon with $N$ sides by translations, in a geometry where the condition of @thm:scc-gluing holds.

1. Let $N = 4g$ with $g \ge 2$. Show that all vertices are in one class. Find the angle, the circumradius and the genus.
2. Let $N = 4g + 2$ with $g \ge 1$. Show that there are two classes of vertices. Find the angle and the genus. What happens for $g = 1$?
:::

::: exercise exr:scc-seifert-weber {level=3}
Number the faces of a dodecahedron: $0$ is the top, $1, \dots, 5$ are its neighbours in their order, and $f'$ is opposite to $f$. Glue $f'$ to $f$ with the turn by $\frac{3}{10}$. Show that the edges form six classes of five. Then deduce from $\chi = 0$ that there is one class of vertices.
:::

::: exercise exr:scc-buser {level=4 source=buser1985}
Give a second proof of Step 3 of @thm:scc-bieberbach, without Step 1. Suppose that $\Gamma$ has elements with $0 < |A - 1| \le \frac12$, and take such a $g$ with the least $|a|$. Let $E$ be the space of the vectors $x$ with $|(A - 1)x| = |A - 1|\,|x|$. Consider the $h \in \Gamma$ with small $|B - 1|$ and with $b$ nearer to $E$ than to $E^\perp$. Take a shortest $b \ne 0$, and look at $[g, h]$. Then compare your proof with the geometric proof in the paper.
:::

::: exercise exr:scc-wolf {level=4 source=wolf2011}
Look up the list of the finite groups that act freely by isometries on $S^3$, that is, of the finite groups that are $\pi_1$ of a spherical space form of dimension $3$. Check for each group of the list that it does act in this way.
:::

::: exercise exr:scc-words {level=2 compute=true}
Compute all reduced words of at most $8$ letters in the octagon group with exact numbers. List the ten least lengths of closed geodesics, each with the least number of letters. How do you know that no length is missing?
:::

::: exercise exr:scc-lean {level=2 lean=true}
Prove in Lean the step of @thm:scc-even for $n = 2$.

```lean
open Matrix in
example (A : Matrix (Fin 3) (Fin 3) ℝ) (h : A * Aᵀ = 1) (hd : A.det = 1) :
    (A - 1).det = 0 := by
  sorry
```
:::
