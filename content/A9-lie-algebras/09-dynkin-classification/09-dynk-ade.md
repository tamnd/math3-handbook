---
title: The diagrams A, D and E elsewhere
---

The diagrams with single edges only are $A_n$, $D_n$, $E_6$, $E_7$ and $E_8$. They appear in several other classifications that begin without any Lie algebra. This section shows one of them and then gets the other diagrams back from these.

## Quivers

A quiver is a directed graph, and a representation of it puts a vector space at each vertex and a linear map on each arrow (@def:lmod-quiver-representation). Representations are modules over the path algebra (@prop:lmod-quiver-modules). So they have direct sums, and a nonzero representation is indecomposable if it is not a direct sum of two nonzero ones. We take spaces of finite dimension over an algebraically closed field $k$. The dimension vector $d$ of a representation has the dimension of the space at the vertex $i$ in place $i$.

::: proposition prop:dynk-gabriel (Gabriel's theorem, without proof) {lean="none: Mathlib has no quiver representations of finite type, and the book gives no proof"}
Let $\Omega$ be a finite connected quiver. It has only finitely many indecomposable representations up to isomorphism if and only if its graph, without the directions, is one of $A_n$, $D_n$, $E_6$, $E_7$ and $E_8$. In this case, the dimension vector gives a bijection from the isomorphism classes of the indecomposable representations to the positive roots, written as vectors of coefficients in the simple roots.
:::

The proof is in [@gabriel1972]. The number of classes does not depend on the directions of the arrows, since the positive roots do not depend on them.

::: example ex:dynk-quiver-a3 (The quiver of type $A_3$)
Take the quiver $1 \to 2 \to 3$. By the proposition there are six indecomposable representations, one for each positive root of $A_3$. They have the space $k$ at some vertices in a row, the identity between them and $0$ elsewhere.

| Positive root | Dimension vector | Representation |
| --- | --- | --- |
| $\alpha_1$ | $(1, 0, 0)$ | $k \to 0 \to 0$ |
| $\alpha_2$ | $(0, 1, 0)$ | $0 \to k \to 0$ |
| $\alpha_3$ | $(0, 0, 1)$ | $0 \to 0 \to k$ |
| $\alpha_1 + \alpha_2$ | $(1, 1, 0)$ | $k \to k \to 0$ |
| $\alpha_2 + \alpha_3$ | $(0, 1, 1)$ | $0 \to k \to k$ |
| $\alpha_1 + \alpha_2 + \alpha_3$ | $(1, 1, 1)$ | $k \to k \to k$ |

So two linear maps $V_1 \to V_2 \to V_3$ are described up to isomorphism by six numbers, the multiplicities of these representations. @exr:dynk-gabriel proves this case.
:::

Why do the diagrams come in? For a dimension vector $d$ put
$$ q(d) = \sum_i d_i^2 - \sum_{i \to j} d_id_j . $$ {#eq:dynk-quiver-form}
The first sum is the dimension of the group of all changes of bases. The second one is the dimension of the space of all representations with the dimension vector $d$. A common scalar in all spaces changes nothing. So there can be finitely many classes only if $q(d) \geq 1$ for all $d \neq 0$ with entries $\geq 0$. But $q(d) = \tfrac12(\beta, \beta)$ for $\beta = \sum d_i\alpha_i$, if all $\alpha_i$ have the squared length $2$ and the graph gives the inner products. So the condition on the quiver is the condition of Section 9.4 on a set of vectors: the lengths must be positive. For the positive roots $q(d) = 1$.

## Folding

The diagrams with arrows can be obtained from those without. Some diagrams of the types A, D and E have a symmetry, a permutation $\sigma$ of the vertices that keeps the edges. We take the average of each orbit of simple roots.

::: example ex:dynk-fold-d4 (From $D_4$ to $G_2$)
The diagram $D_4$ has the vertex $2$ in the middle, and $\sigma$ permutes the vertices $1, 3, 4$ in a cycle. Put
$$ \beta_1 = \tfrac13(\alpha_1 + \alpha_3 + \alpha_4), \qquad \beta_2 = \alpha_2 . $$
The three roots in $\beta_1$ are orthogonal, so $(\beta_1, \beta_1) = \tfrac19 \cdot 6 = \tfrac23$. Also $(\beta_2, \beta_2) = 2$ and $(\beta_1, \beta_2) = \tfrac13 \cdot (-3) = -1$. So $\langle\beta_1, \beta_2\rangle = -1$ and $\langle\beta_2, \beta_1\rangle = -2 : \tfrac23 = -3$. This is the Cartan matrix of $G_2$ with $\beta_1$ short.
:::

The same computation works when $\sigma$ has order $2$ and no edge joins two vertices of the same orbit. A vertex that $\sigma$ fixes gives a long root with the squared length $2$. An orbit with two vertices gives a short root with the squared length $1$. A long root and a short root that are joined have the inner product $-1$, and two short ones have $-\tfrac12$.

| Diagram | Orbits | Result |
| --- | --- | --- |
| $A_{2n-1}$, $n \geq 2$ | $\{i, 2n - i\}$ for $i < n$, and $\{n\}$ | $C_n$ |
| $D_{n+1}$, $n \geq 3$ | $\{i\}$ for $i < n$, and $\{n, n + 1\}$ | $B_n$ |
| $E_6$ | $\{2\}, \{4\}, \{3, 5\}, \{1, 6\}$ | $F_4$ |
| $D_4$ | $\{2\}, \{1, 3, 4\}$ | $G_2$ |

In $E_6$ the orbits form the chain $\{2\}, \{4\}, \{3, 5\}, \{1, 6\}$ with two long and two short roots, so it is the chain $1, 2, 3, 4$ of $F_4$ (@fig:dynk-folding). In $A_{2n-1}$ the only long root is the last one, as in $C_n$. In $D_{n+1}$ the only short root is the last one, as in $B_n$. So the types A, D and E contain the whole classification: the other four types are their images under symmetries.

::: figure fig:dynk-folding {fig=a9-dynk-folding width=0.95}
Folding along a symmetry: $E_6$ gives $F_4$ (left) and $D_4$ gives $G_2$ (right). The vertices of an orbit stand above each other and have the same color. The numbers of the lower diagrams are those of $F_4$ and $G_2$.
:::

::: check chk:dynk-ade
1. How many indecomposable representations does a quiver with the graph $D_4$ have up to isomorphism?
2. Compute $q(d)$ for the quiver with one vertex in the middle, four arrows from the other vertices to it, and $d = (2; 1, 1, 1, 1)$. What does the result say about the number of classes?
3. Fold $A_3$ along its symmetry, and find the Cartan matrix of the two averages.
:::
