---
title: Pointwise convergence
---

Let $X$ be a set and $Y$ a topological space. The set $Y^X$ of all maps $X \to Y$ is the product of copies of $Y$, one for each point of $X$, and the projection to the factor at $x$ is the map $f \mapsto f(x)$. So $Y^X$ has the product topology of @def:spq-product.

::: definition def:fsp-pointwise (Topology of pointwise convergence)
The **topology of pointwise convergence** on $Y^X$ is the product topology. Its subbasic open sets are the sets $\{ f : f(x) \in U \}$ with $x \in X$ and $U$ open in $Y$. When $X$ and $Y$ are spaces, the set $C(X, Y)$ of the continuous maps has the subspace topology.
:::

::: lean def:fsp-pointwise
:::

A basic neighbourhood of $f$ fixes finitely many points $x_1, \dots, x_k$ and open sets $U_i \ni f(x_i)$, and it holds the maps $g$ with $g(x_i) \in U_i$ for each $i$. The graph of $g$ must pass through $k$ windows, and it is free elsewhere (@fig:fsp-pointwise).

::: figure fig:fsp-pointwise {fig=g1-fsp-pointwise width=0.7}
A basic neighbourhood of $f$ in the topology of pointwise convergence on $\mathbb{R}^{[0, 1]}$. It fixes three points $x_1, x_2, x_3$ and an open interval around each value $f(x_i)$. The map $g$ passes through the three windows, so it lies in the neighbourhood, although it is far from $f$ between them.
:::

The name comes from the next proposition, which is @lem:tych-projection for nets in place of filters.

::: proposition prop:fsp-pointwise-product (Convergence in the product)
A net $(f_i)$ in $Y^X$ converges to $f$ in the topology of pointwise convergence exactly when $f_i(x) \to f(x)$ in $Y$ for each $x \in X$.
:::

::: lean prop:fsp-pointwise-product
:::

@exr:fsp-pointwise-product asks for the proof. Pointwise limits of continuous maps need not be continuous, so $C(X, Y)$ is not a closed subset of $Y^X$ in general. The maps $f_n(x) = x^n$ on $[0, 1]$ are the example of N3 (@ex:nsp-two-failures). They converge pointwise to the map that is $0$ on $[0, 1)$ and $1$ at $1$ (@fig:fsp-power).

::: figure fig:fsp-power {fig=g1-fsp-power width=0.55}
The maps $x^n$ on $[0, 1]$ for $n = 1, 2, 4, 8, 16$. At each point $x < 1$ the values tend to $0$, and at $x = 1$ they are all $1$. The pointwise limit jumps at $1$. No graph of the sequence stays within $1/4$ of the limit on the whole interval.
:::

The space $\mathbb{R}^{[0, 1]}$ is not first countable when it has this topology, and sequences do not find its closed sets. Baire proved in his thesis that a pointwise limit of a sequence of continuous functions on $[0, 1]$ is continuous at the points of a dense set [@baire1899]. The function that is $1$ on $\mathbb{Q}$ and $0$ elsewhere is continuous nowhere, so no sequence in $C([0, 1], \mathbb{R})$ converges to it pointwise. Yet it lies in the closure of $C([0, 1], \mathbb{R})$, since this closure is all of $\mathbb{R}^{[0, 1]}$ (@exr:fsp-closure-dense). A net of continuous functions converges to it, by @thm:fil-closure-nets. So in function spaces the nets of Chapter 8 are necessary.

::: check chk:fsp-pointwise
1. In $\mathbb{R}^{\mathbb{R}}$ with the topology of pointwise convergence, does the sequence $f_n(x) = x/n$ converge? To what?
2. Does the sequence $f_n = n \cdot \mathbf{1}_{\{ 1/n \}}$, which is $n$ at $1/n$ and $0$ elsewhere, converge pointwise on $[0, 1]$?
3. Is the set $\{ f \in \mathbb{R}^{[0, 1]} : f(0) \le f(1) \}$ closed in the topology of pointwise convergence?
:::
