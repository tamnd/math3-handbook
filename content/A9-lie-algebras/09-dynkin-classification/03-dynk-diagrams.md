---
title: Coxeter graphs and Dynkin diagrams
---

A Cartan matrix of rank $8$ has $64$ entries, and most of them are $0$ or $2$. A graph shows the few others at one look.

## Two graphs

::: definition def:dynk-coxeter-graph (Coxeter graph)
Let $C$ be the Cartan matrix of a base $\Delta$ with $n$ elements. The **Coxeter graph** of $\Delta$ has the vertices $1, \dots, n$, and for $i \neq j$ the vertices $i$ and $j$ are joined by $c_{ij}c_{ji}$ edges.
:::

::: lean def:dynk-coxeter-graph
:::

By @eq:rsys-four-cos the number of edges is $4\cos^2\theta$, where $\theta$ is the angle between $\alpha_i$ and $\alpha_j$. So the Coxeter graph records the angles.

| Edges between $i$ and $j$ | Angle of $\alpha_i$ and $\alpha_j$ | Ratio of the lengths | Entries $c_{ij}$ and $c_{ji}$ |
| --- | --- | --- | --- |
| $0$ | $90^\circ$ | any | $0$ and $0$ |
| $1$ | $120^\circ$ | $1$ | $-1$ and $-1$ |
| $2$ | $135^\circ$ | $\sqrt2$ | $-1$ and $-2$, in one of two orders |
| $3$ | $150^\circ$ | $\sqrt3$ | $-1$ and $-3$, in one of two orders |

The graph does not say which of two roots is longer. If there are two or three edges, we have to add this.

::: definition def:dynk-diagram (Dynkin diagram)
The **Dynkin diagram** of $\Delta$ is the Coxeter graph with an arrow on each double and each triple edge. The arrow points from the longer root to the shorter one.
:::

::: lean def:dynk-diagram
:::

An isomorphism of two diagrams is a bijection of the vertices that keeps the numbers of edges and the arrows. We say that two diagrams are the same if they are isomorphic.

The arrow looks like the sign $>$ between two lengths: the large end is at the long root. If the arrow goes from $i$ to $j$, then $(\alpha_i, \alpha_i) = m(\alpha_j, \alpha_j)$ with $m = c_{ij}c_{ji}$. So $c_{ij} = -m$ and $c_{ji} = -1$ by @eq:dynk-entry. This is the rule of Section 9.1. So the diagram and the Cartan matrix contain the same information, and @thm:dynk-cartan-determines gives the following: root systems with the same Dynkin diagram are isomorphic.

By @ex:dynk-classical-matrices the bases of @prop:rsys-classical have the diagrams of the first column of @fig:dynk-opening. In $B_n$ the arrow points to the last vertex, since $\varepsilon_n$ is short. In $C_n$ it points away from the last vertex, since $2\varepsilon_n$ is long.

This is the step from the matrix to the list of edges in the program. The vertices count from $1$ and the indices from $0$.

```go file=examples/A9/dynkin/dynkin.go region=diagram
for i := range c {
    for j := range i {
        switch lines := c[i][j] * c[j][i]; {
        case lines == 0:
        case c[i][j] < -1: // the root j+1 is shorter
            edges = append(edges, Edge{i + 1, j + 1, lines})
        default:
            edges = append(edges, Edge{j + 1, i + 1, lines})
        }
    }
}
```

::: pitfall pit:dynk-arrow
The entry $-2$ stands at $(i, j)$ when the arrow goes from $i$ to $j$. With the transposed convention for the matrix it stands at $(j, i)$, but the arrow is the same. The arrow has a meaning that no convention changes: it points to the short root.
:::

## Connected diagrams

::: proposition prop:dynk-connected (Connected diagrams and irreducible root systems) {lean="none: this library has only that the diagram of an irreducible root system is connected, not the converse and not the components"}
A root system is irreducible if and only if the Dynkin diagram of a base is connected. In general the connected components of the diagram are the Dynkin diagrams of the irreducible parts of $\Phi$.
:::

::: proof
The diagram is not connected exactly when $\Delta$ is the union of two nonempty subsets without an edge between them. No edge means orthogonal. So the first claim is @prop:rsys-irreducible-base.

For the second claim let $\Phi$ be the orthogonal union of its irreducible parts $\Phi_1, \dots, \Phi_m$, and put $\Delta_k = \Delta \cap \Phi_k$. A root $\beta \in \Phi_k$ is a combination of $\Delta$. The spans of the parts are orthogonal to each other, so only elements of $\Delta_k$ occur. So $\Delta_k$ is a base of $\Phi_k$. Its diagram is connected by the first claim, and there is no edge between $\Delta_k$ and $\Delta_l$ for $k \neq l$.
:::

So it is enough to find the connected diagrams. For a semisimple Lie algebra the components of the diagram belong to the simple ideals, by @thm:rsys-simple-irreducible and @thm:kill-simple-ideals.

::: example ex:dynk-components (A diagram with two components)
Take the diagram with a single edge between $1$ and $2$ and one more vertex $3$. It belongs to the orthogonal union of $A_2$ and $A_1$. The root system has $6 + 2 = 8$ roots and rank $3$. The algebra $\mathfrak{sl}_3 \oplus \mathfrak{sl}_2$ has this root system and the dimension $3 + 8 = 11$.
:::

Does the diagram depend on the base? The definition uses one base of $\Phi$. Section 9.6 shows by counting that all bases of an irreducible root system have the same diagram. Until then we speak of the diagram of a base.

::: check chk:dynk-diagrams
1. Draw the Dynkin diagram of the base $\varepsilon_1 - \varepsilon_2, \varepsilon_2$ of $B_2$ and of the base $\varepsilon_1 - \varepsilon_2, 2\varepsilon_2$ of $C_2$. Are they the same?
2. How does the Dynkin diagram of the dual root system arise from the one of $\Phi$?
3. Show that a base of an irreducible root system of rank $n$ has at least $n - 1$ pairs of joined roots.
:::
