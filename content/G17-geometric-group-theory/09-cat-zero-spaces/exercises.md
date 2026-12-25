---
title: Exercises
---

::: exercise exr:catz-tripod {level=1}
A tripod has the legs $1, 2, 3$. Compute its three medians, and compare them with the medians of the comparison triangle.
:::

::: exercise exr:catz-circle {level=1}
Show that a circle of length $L$ is not a CAT(0) space. Find $p, x, y$ and a midpoint $m$ for which @eq:catz-cn is false.
:::

::: exercise exr:catz-max-norm {level=1}
Show that $\mathbb{R}^2$ with the distance $\max(|x_1 - y_1|, |x_2 - y_2|)$ is not a CAT(0) space. Find all midpoints of $(0, 0)$ and $(2, 0)$.
:::

::: exercise exr:catz-tree-lengths {level=1}
The free group on $a, b$ acts on the tree of its Cayley graph. Find the translation lengths and the axes of $a$, $ab$ and $aba^{-1}$.
:::

::: exercise exr:catz-convex-subset {level=2}
Show that a convex subset of a CAT(0) space is a CAT(0) space. Is the plane without an open disc one, with the lengths of paths as distance?
:::

::: exercise exr:catz-limit {level=2}
Let $g$ be an isometry of a CAT(0) space $X$ and $x \in X$. Show that $\frac1n d(x, g^nx) \to \ell(g)$. Compare $m$ and $gm$ for the midpoint $m$ of $[x, gx]$.
:::

::: exercise exr:catz-convex-distance {level=2}
Prove @eq:catz-convex. Let $C$ be a convex subset of a CAT(0) space. Show that the distance from $C$ is a convex function on each geodesic.
:::

::: exercise exr:catz-genus-two {level=2}
Glue three squares along the words $abAP$, $pBqD$ and $cdCQ$. Show that the result is a surface of genus $2$ with one vertex. A closed surface of genus $g \geq 2$ is made of squares with at least five at each vertex. How many vertices can it have at most?
:::

::: exercise exr:catz-two-trees {level=3}
Let $F$ be free of rank $2$ and $T$ its tree. Show that $F \times F$ acts geometrically on $T \times T$. For lines $c, c'$ through the vertex $1$ of $T$, $c \times c'$ is a flat plane. When does a subgroup $\mathbb{Z}^2$ of $F \times F$ act on it with a compact quotient?
:::

::: exercise exr:catz-central {level=3}
Let $z$ be a central element of infinite order in a CAT(0) group $G$. Find a homomorphism $\varphi \colon G \to \mathbb{Z}$ with $\varphi(z) \neq 0$, and a subgroup $N \times \langle z \rangle$ of finite index. Why does this exclude the Heisenberg group again?
:::

::: exercise exr:catz-braids {level=3}
Show that the braid group $B_3$ of @eq:pres-braid-group is $\langle x, y \mid x^2 = y^3 \rangle$. Glue a strip of width $1$ to two circles, with one side twice around the first and the other side three times around the second. Show that $B_3$ acts geometrically on the product of a tree and a line.
:::

::: exercise exr:catz-solvable {level=4 source=gromollwolf1971}
Let $S$ be a solvable subgroup of a CAT(0) group $G$. Show that $S$ is finitely generated and has an abelian subgroup of finite index. Show first that an increasing sequence of subgroups that all have an abelian subgroup of finite index stops.
:::

::: exercise exr:catz-random-centre {level=2 compute=true}
Take $1000$ random vertices of a random tree with $5000$ vertices, and $1000$ random points of a disc with radius $3$ in $\mathbb{H}^2$. Compute the circumradius and half of the largest distance.
:::

::: exercise exr:catz-lean-cn {level=2 lean=true}
Prove in Lean that @eq:catz-cn is an equality in each real vector space with an inner product.
:::

## Talk about it

1. A surveyor knows only the distances between points. How can he find out that he does not live on a sphere?
2. Two ants walk along parallel lines in a CAT(0) space. What can they say about the space between them?
