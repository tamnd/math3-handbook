---
title: Labelled trees and mappings
---

A rooted tree is a root together with the trees that hang from it, and the trees that hang from a vertex have no order. For unlabelled trees this needed the multiset construction and the series $H(x^k)$ (@thm:smb-rooted-trees). For labelled trees the set construction does the job, and the equation is short. The same trees, joined in cycles, describe all maps of a finite set into itself.

## Rooted labelled trees

Let $\mathcal{T}$ be the class of the [[rooted-tree|rooted trees]] whose vertex set is $[n]$ for some $n \ge 1$. Remove the root of such a tree. Each child of the root becomes the root of a subtree, and the subtrees lie on label sets that split the other $n - 1$ labels. So a rooted tree is the root, an atom, together with a set of rooted trees, as in @fig:lbl-tree-equation.

::: figure fig:lbl-tree-equation {fig=d2-lbl-tree-equation width=0.85}
A rooted tree on $[9]$ with the root 6 at the top. Its three subtrees, on the label sets $\{1, 4, 8\}$, $\{2, 9\}$ and $\{3, 5, 7\}$, are each in their own colour. The tree is the labelled product of the root and the set of the three subtrees.
:::

::: theorem thm:lbl-tree-equation (The tree equation) {lean="none: needs labelled rooted trees and Lagrange inversion"}
Let $t_n$ be the number of rooted trees on $[n]$, and let $T(x) = \sum_{n \ge 1} t_n x^n/n!$. Then
$$ \mathcal{T} \cong \mathcal{Z} \star \operatorname{SET}(\mathcal{T}) , \qquad T(x) = x \exp T(x) , $$ {#eq:lbl-tree-equation}
and $T(x)$ is the only series with the constant term 0 that satisfies this equation. Moreover $t_n = n^{n-1}$.
:::

::: proof
The map that sends a tree to its root and the set of its subtrees is a bijection, since the root and the subtrees give back the tree. Its inverse joins the root to the root of each subtree. So the isomorphism holds, and @thm:lbl-product and @thm:lbl-set-cycle give the equation.

Let $S$ be any series with $s_0 = 0$ and $S = x \exp S$. The coefficient of $x^n$ in $x \exp S$ is the coefficient of $x^{n-1}$ in $\exp S$, and it depends only on $s_1, \dots, s_{n-1}$. So the equation fixes $s_n$ from the earlier coefficients, and $S = T$ by induction on $n$.

For the count, Cayley's formula (@thm:cayley-formula) gives $n^{n-2}$ trees on $[n]$ for $n \ge 2$. Each has $n$ choices of a root, so $t_n = n^{n-1}$, and $t_1 = 1$ as well.
:::

The equation determines $T$, so it determines the numbers $n^{n-1}$. Iterating it gives $T = x + x^2 + \frac{3}{2} x^3 + \dots$, that is, $t_1, t_2, t_3 = 1, 2, 9$. Chapter 12 reads off $t_n = n^{n-1}$ from the equation by Lagrange inversion, which gives a proof of Cayley's formula with no bijection.

A rooted forest on $[n]$ is a set of rooted trees on label sets that split $[n]$. By @thm:lbl-set-cycle its series is $\exp T(x)$, and @eq:lbl-tree-equation says that $\exp T(x) = T(x)/x$. So the rooted forests on $[n]$ are as many as the rooted trees on $[n + 1]$, divided by $n + 1$:
$$ \frac{(n + 1)^n}{n + 1} = (n + 1)^{n-1} . $$
A direct bijection adds a new vertex $n + 1$ as the root, joined to the roots of the forest.

## Mappings

::: definition def:lbl-mapping (Mapping)
A mapping of $[n]$ is a function $f \colon [n] \to [n]$. Its **functional graph** is the directed graph on $[n]$ with an arc from $i$ to $f(i)$ for each $i$. A point $i$ is cyclic if $f^k(i) = i$ for some $k \ge 1$.
:::

::: lean def:lbl-mapping
:::

There are $n^n$ mappings of $[n]$, by the count of functions of D1. @fig:lbl-mapping draws the functional graph of a mapping of $[12]$. Each vertex has exactly one arc out of it. Follow the arcs from a point $i$: the points $i, f(i), f^2(i), \dots$ lie in a finite set, so two of them are equal, and from then on the path goes round a cycle.

::: figure fig:lbl-mapping {fig=d2-lbl-mapping width=0.9}
The functional graph of a mapping of $[12]$. It has two components. The cyclic points 3, 7 and 11 form a cycle, and the cyclic point 5 is a fixed point. Each cyclic point is the root of a tree of points that reach it first, and each tree has its own colour. The arcs point towards the cycles.
:::

::: theorem thm:lbl-mappings (Mappings) {lean="none: this library has only the number of mappings, not the decomposition and the series"}
Let $\mathcal{M}$ be the class of the mappings, with $m_n = n^n$. Then $\mathcal{M} \cong \operatorname{SET}(\operatorname{CYC}(\mathcal{T}))$, and
$$ M(x) = \sum_{n \ge 0} n^n \frac{x^n}{n!} = \frac{1}{1 - T(x)} . $$ {#eq:lbl-mappings}
The connected mappings, whose functional graph is connected as an undirected graph, have the series $\log \frac{1}{1 - T(x)}$.
:::

::: proof
Let $f$ be a mapping of $[n]$, and let $Z$ be its set of cyclic points. If $i \in Z$ with $f^k(i) = i$, then $f(i)$ is cyclic too, since $f^k(f(i)) = f(i)$. So $f$ maps $Z$ to $Z$. It is onto $Z$, since $i = f(f^{k-1}(i))$, and a map of a finite set onto itself is a permutation. Each point $i$ reaches $Z$, by the remark before the figure. Let $r(i)$ be the first cyclic point on the path from $i$.

For $c \in Z$, the points $i$ with $r(i) = c$ and the arcs from $i$ to $f(i)$ for $i \ne c$ form a tree with the root $c$. Indeed, each such $i \ne c$ has one arc towards $c$, and the path from $i$ ends at $c$. So $f$ gives a set of cycles, the cycles of $f$ on $Z$, in which each cyclic point carries a rooted tree. Conversely, such a set of cycles of trees gives back $f$: send each non-root point to its parent, and each root to the next root on its cycle. These maps are inverse to each other. So $\mathcal{M} \cong \operatorname{SET}(\operatorname{CYC}(\mathcal{T}))$, and the series is $\exp \log \frac{1}{1 - T} = \frac{1}{1 - T}$.

A component of the functional graph is one cycle of trees. So the connected mappings form $\operatorname{CYC}(\mathcal{T})$, with the series $\log \frac{1}{1 - T}$.
:::

For $n = 3$, @eq:lbl-mappings gives $3! \, [x^3] (T + T^2 + T^3) = 6 \bigl( \frac32 + 2 + 1 \bigr) = 27 = 3^3$. The connected mappings of $[n]$ number $1, 3, 17, 142, 1569$ for $n \le 5$. In `examples/D2/labelled` the function `Mappings` computes $T$ by iterating $T \gets x \exp T$, and then the coefficients of $1/(1 - T)$. The test checks them against $n^n$ for $n \le 11$.

The structure of @thm:lbl-mappings is the base of the study of random mappings, which are behind [Pollard's rho method]{.idx} for factoring integers. A random mapping of $[n]$ has about $\sqrt{\pi n/2}$ cyclic points on average, and Chapter 11 gives the tools for such estimates.

::: check chk:lbl-trees
1. Compute $t_4$ from @eq:lbl-tree-equation by comparing the coefficients of $x^4$, and check it against $4^3$.
2. For the mapping $f$ of $[6]$ with $f = (2, 3, 1, 1, 4, 6)$ in one-line notation, find the cyclic points and the tree of each.
3. Count the rooted forests on $[3]$ by listing them by their number of trees.
:::
