---
title: Exercises
---

::: exercise exr:amen-cube {level=1}
Let $F$ be the cube of the points $(p, q, r) \in \mathbb{Z}^3$ with $0 \leq p, q, r < n$. Compute $|\partial F| / |F|$ for the usual six generators.
:::

::: exercise exr:amen-product {level=1}
Show that $F_2 \times \mathbb{Z}$ is not amenable, although it has a normal subgroup $\mathbb{Z}$ that is.
:::

::: exercise exr:amen-tree-balls {level=1}
Compute $|\partial F| / |F|$ for the ball $F = B(r)$ in $F_2$, and find the limit for $r \to \infty$.
:::

::: exercise exr:amen-squares {level=1}
Show that each invariant finitely additive measure on $\mathbb{Z}$ gives the set $Q = \{ 0, 1, 4, 9, \dots \}$ of the squares the measure $0$.
:::

::: exercise exr:amen-two-normal {level=2}
Let $M$ and $N$ be amenable normal subgroups of $G$. Show that $MN$ is amenable.
:::

::: exercise exr:amen-return-integers {level=2}
Let $S = \{ 1, -1 \}$ in $\mathbb{Z}$. Show that $p_{2n}(1)$, the chance to be back at $0$ after $2n$ steps, satisfies $\sqrt{\pi n} \, p_{2n}(1) \to 1$. What is $\|A\|$?
:::

::: exercise exr:amen-sl2 {level=2}
Show that $SL(2, \mathbb{Z})$ is not amenable, first with @ex:hypg-sanov. Then give a proof without a free group. Move an invariant measure to the orbit of the vector $(1, 0)$, and use the two sets $|x| > |y|$ and $|x| < |y|$ of the plane.
:::

::: exercise exr:amen-finite-normal {level=2}
Let $N$ be a finite normal subgroup of $G$. Show that $G$ is amenable exactly if $G/N$ is. Do not assume that $G$ is finitely generated.
:::

::: exercise exr:amen-solvable-sets {level=3}
Write the elements of $BS(1, 2)$ as maps $u \mapsto 2^ku + d$ with $k \in \mathbb{Z}$ and $d \in \mathbb{Z}[\frac12]$. The generators are $a \colon u \mapsto u + 1$ and $t \colon u \mapsto 2u$ with their inverses. Find finite sets $F_n$ with $|\partial F_n| / |F_n| \leq \frac4n$, and compute the ratio exactly.
:::

::: exercise exr:amen-compact {level=3}
An amenable group $G$ acts by homeomorphisms on a nonempty compact metric space $X$. Show that there is a Borel probability measure $\nu$ on $X$ with $\nu(gE) = \nu(E)$ for all $g \in G$ and all Borel sets $E$. Show that the action of $F_2$ on the space of its infinite reduced words (multiply from the left and reduce) keeps no probability measure.
:::

::: exercise exr:amen-four-pieces {level=3}
Show that a paradoxical decomposition has at least four pieces. Show that a group that has one with exactly four pieces contains a free group of rank $2$.
:::

::: exercise exr:amen-chou {level=4 source=chou1980}
Let $G$ be a finitely generated elementary amenable group in which each element has finite order. Show that $G$ is finite. Deduce that Grigorchuk's group $\mathfrak{G}$ is amenable but not elementary amenable.
:::

::: exercise exr:amen-ball-norms {level=2 compute=true}
Compute the numbers $\lambda_R$ of @prop:amen-finite-bounds for $R \leq 10$, for the Heisenberg group with $x^{\pm 1}, y^{\pm 1}$ and for $F_2$. Show that for $F_2$ functions of $|x|$ are enough, so a matrix with $R + 1$ rows gives $\lambda_R$. How fast do the numbers come near to $\|A\|$?
:::

::: exercise exr:amen-lean-gap {level=2 lean=true}
For $F_2$ the first inequality of @eq:amen-cheeger says $\frac18 \leq 1 - \frac{\sqrt3}{2}$. Prove this in Lean.
:::

## Talk about it

1. Explain with coins why a large square of the plane lattice is poor and the tree is rich.
2. A friend says that a group of exponential growth cannot be amenable, since its balls have large boundaries. What is wrong?
