---
title: Exercises
---

::: exercise exr:gend-comb {level=1}
The *comb* has the vertices $(m, j)$ with integers $m, j \geq 0$. The edges join $(m, 0)$ to $(m + 1, 0)$ and $(m, j)$ to $(m, j + 1)$. Find all ends of the comb. Which of them are isolated points of the space of ends?
:::

::: exercise exr:gend-prism {level=1}
Show with finite sets of vertices, and without a theorem of this chapter, that $\mathbb{Z} \times \mathbb{Z}/5$ has two ends.
:::

::: exercise exr:gend-free-parts {level=1}
Let $X$ be the Cayley graph of $F_r$ for a basis with $r \geq 2$ elements. How many components does $X$ have after we remove all vertices of length at most $n$? For $F_2$ show that the number is $4 \cdot 3^n$. What is it if we remove only the vertices of length less than $n$, for $n \geq 1$?
:::

::: exercise exr:gend-ladder {level=1}
Let $A$ be a cut of the ladder, the graph of $\mathbb{Z} \times \mathbb{Z}/2$ in @ex:gend-narrow. Show that $A$ is not narrow if a rung lies in $\partial A$. Find all narrow cuts.
:::

::: exercise exr:gend-finite-normal {level=2}
Let $N$ be a finite normal subgroup of the finitely generated group $G$. Show that $\operatorname{Ends}(G)$ and $\operatorname{Ends}(G/N)$ are homeomorphic, and that each element of $N$ fixes each end of $G$.
:::

::: exercise exr:gend-no-group {level=2}
Find a locally finite graph with two ends on which no group acts with finitely many orbits of vertices.
:::

::: exercise exr:gend-torsion {level=2}
Show that an infinite finitely generated group in which each element has finite order does not have two ends. Now let $G$ have two ends. Show that the elements of finite order form a subgroup exactly if $G$ fixes both ends.
:::

::: exercise exr:gend-hyperbolic-plane {level=2}
Show that $\mathbb{H}^2$ has one end.
:::

::: exercise exr:gend-bs {level=3}
Show that $BS(1, 2)$ has one end. Use the pairs $(k, d)$ of @sec:wmet-gallery and the finite sets $Q_n$ of the pairs with $|k| \leq n$, $|d| \leq n$ and $2^nd \in \mathbb{Z}$.
:::

::: exercise exr:gend-free-product {level=3}
Let $G_1$ and $G_2$ be finitely generated groups that are not trivial and not both of order $2$. Show that $G_1 * G_2$ has infinitely many ends.
:::

::: exercise exr:gend-normal {level=3}
Let $G$ be a finitely generated group with a finitely generated normal subgroup $N$ that is infinite and has infinite index. Show that $G$ has one end.
:::

::: exercise exr:gend-dunwoody {level=4 source=dunwoody1982}
Let $X$ be a connected graph whose vertices may have infinitely many edges. Suppose that there is a set $A$ of vertices such that $\partial A$ is finite and $A$ and $A^*$ both contain a ray. Show that there is such a set $A$ that is nested with $gA$ for each automorphism $g$ of $X$. Deduce that the pairs $\{ gA, gA^* \}$ are the edges of a tree on which the automorphisms of $X$ act.
:::

::: exercise exr:gend-extra-generator {level=2 compute=true}
Take $\mathbb{Z}/2 * \mathbb{Z}/3$ with the generators $c$, $u$ and $cu$. Compute the narrow cuts through each edge at $1$ in the ball $B(9)$. Then find $k$ and all narrow cuts of the infinite graph with a proof.
:::

::: exercise exr:gend-lean-corners {level=2 lean=true}
Prove the inequality of @lem:gend-corners in Lean for two sets of vertices of a finite graph.
:::

## Talk about it

1. Explain without formulas why a group cannot have exactly three ends, although a graph can.
2. A road map has places where few roads cross a line. Which properties of narrow cuts does such a line have, and which can fail in a finite map?
