---
title: Functions on chains
---

This section solves the problem of the chapter opening, and it turns the solution into cochains and the coboundary.

## A problem on a graph

Let $\mathcal{K}$ be the simplicial complex with the vertices $0, 1, \ldots, 5$ and the six triangles
$$ \{0, 1, 3\}, \quad \{1, 3, 4\}, \quad \{1, 2, 4\}, \quad \{2, 4, 5\}, \quad \{0, 2, 5\}, \quad \{0, 3, 5\} , $$ {#eq:coh-annulus}
with all their edges and vertices (@fig:coh-opening). The outer triangle $0, 1, 2$ and the inner triangle $3, 4, 5$ are not filled, so the space $|\mathcal{K}|$ is an annulus. We orient each edge from its smaller vertex to its larger vertex, and we write $[u, v]$ for the edge with $u < v$.

Put a number $f([u, v])$ on each edge. Walk around a closed path of edges, add $f$ of each edge that the walk runs along its arrow, and subtract $f$ of each edge that it runs against its arrow. Call the result the sum of $f$ around the path. In @fig:coh-opening the values are
$$ f([0,1]) = 2, \ f([1,2]) = -1, \ f([0,2]) = 2, \ f([3,4]) = 2, \ f([4,5]) = -3, \ f([3,5]) = 0 , $$
on the two triangles of the boundary, and on the six edges between them
$$ f([0,3]) = 1, \ f([1,3]) = -1, \ f([1,4]) = 1, \ f([2,4]) = 2, \ f([2,5]) = -1, \ f([0,5]) = 1 . $$
Around the triangle $\{0, 1, 3\}$ the sum is $f([0,1]) + f([1,3]) - f([0,3]) = 2 - 1 - 1 = 0$, and the other five triangles also give $0$.

Is $f$ a difference of values at the vertices? That is, is there a function $g$ on the vertices with $f([u, v]) = g(v) - g(u)$ for each edge? Such an $f$ has the sum $0$ around each closed path, since the values of $g$ cancel in pairs. But around the inner triangle,
$$ f([3,4]) + f([4,5]) - f([3,5]) = 2 - 3 - 0 = -1 \ne 0 . $$
So no such $g$ exists. The reason is the hole: the inner triangle is a cycle that bounds no chain of triangles.

## Cochains and the coboundary

The simplicial chains of $\mathcal{K}$ are the free abelian groups $C_n$ on the $n$-simplices, with the boundary $\partial$ of Chapter 6 (@def:shom-chain-complex). A function $f$ on the edges extends linearly to a homomorphism $f \colon C_1 \to \mathbb{Z}$. The sum of $f$ around a closed path is $f(z)$ for the $1$-cycle $z$ of the path. The condition on the triangles says that $f(\partial \sigma) = 0$ for each triangle $\sigma$.

In general, an *$n$-cochain* of a chain complex $C$ with values in an abelian group $G$ is a homomorphism $\varphi \colon C_n \to G$. On a complex with a basis of simplices it is the same as a function from the $n$-simplices to $G$. The *coboundary* of $\varphi$ is the $(n + 1)$-cochain
$$ \delta \varphi = \varphi \circ \partial_{n+1} , \qquad (\delta \varphi)(\sigma) = \varphi(\partial \sigma) . $$ {#eq:coh-coboundary}
For a $0$-cochain $g$, a function on the vertices, this gives $(\delta g)([u, v]) = g(v) - g(u)$. For a $1$-cochain $f$ and a triangle $[u, v, w]$ with $u < v < w$, it gives
$$ (\delta f)([u, v, w]) = f([v, w]) - f([u, w]) + f([u, v]) , $$
the sum of $f$ around the triangle. @fig:coh-coboundary shows both steps on one triangle.

::: figure fig:coh-coboundary {fig=g5-coh-coboundary width=0.85}
The coboundary on one triangle. (a) A function $g$ on the vertices. (b) Its coboundary $\delta g$ on the edges, the value at the head minus the value at the tail. (c) The value of $\delta \delta g$ on the triangle, the sum of $\delta g$ around it, which is $0$.
:::

Since $\partial \partial = 0$, we get $\delta \delta \varphi = \varphi \circ \partial \circ \partial = 0$. A cochain $\varphi$ with $\delta \varphi = 0$ is a *cocycle*, and a cochain of the form $\delta \psi$ is a *coboundary*. In this language the opening problem reads: $f$ is a $1$-cocycle of $\mathcal{K}$, and it is not a coboundary. Section 9.4 defines the quotient, the cohomology group.

The evaluation of a cocycle on a cycle depends only on the classes of both. If $z = z' + \partial c$, then $f(z) = f(z') + (\delta f)(c) = f(z')$. If $f = f' + \delta g$, then $f(z) = f'(z) + g(\partial z) = f'(z)$.

## Kirchhoff's voltage law

An electric network is a graph with a voltage drop $v(e)$ on each edge $e$, measured along its arrow. Kirchhoff's voltage law says that the drops add up to $0$ around each closed path. Then the sum $g(x)$ of the drops along a path from a fixed vertex to $x$ does not depend on the path, so $v = \delta g$ is the coboundary of the potential $g$.

The cocycle condition $\delta v = 0$ is weaker: on the complex of @eq:coh-annulus it is the law for the triangles only. A voltage that obeys it can still give a drop $-1$ around the hole.

::: check chk:coh-examples
1. Let $g$ be the function on the vertices of $\mathcal{K}$ with $g(0) = 0$, $g(1) = 2$, $g(2) = g(3) = 1$, $g(4) = 3$ and $g(5) = 0$. Compute $\delta g$ on the six edges of the two boundary triangles.
2. Let $f$ be a $1$-cocycle of a graph with no triangles. What does the condition $\delta f = 0$ say?
3. Show that each $1$-cocycle of the boundary of a tetrahedron, with its four triangles, is a coboundary.
:::
