---
title: Complemented subspaces
---

Chapter 1 showed that the range of a bounded projection is a complemented subspace (@def:bsp-complemented), and it promised the converse. The closed graph theorem proves it.

::: theorem thm:omap-complemented (Complemented subspaces and projections)
Let $X$ be a Banach space.

1. Let $P \colon X \to X$ be linear with $P^2 = P$. If the range and the kernel of $P$ are closed, then $P$ is bounded.
2. A closed subspace $M$ of $X$ is complemented if and only if it is the range of a bounded projection.
:::

::: proof
1. Let $M$ be the range and $N$ the kernel of $P$. Each $x$ is $P x + (x - P x)$ with $P x \in M$ and $x - P x \in N$. Let $x_k \to x$ and $P x_k \to y$. Then $y \in M$, since $M$ is closed, and $x_k - P x_k \to x - y$ lies in $N$, since $N$ is closed. So $P x = P y + P(x - y) = y$. The graph of $P$ is closed, and @thm:omap-closed-graph shows that $P$ is bounded.
2. Chapter 1 proved that the range of a bounded projection is complemented. Conversely, let $X = M + N$ with $N$ closed and $M \cap N = \{0\}$. Each $x$ is $m + n$ in exactly one way, and $P(m + n) = m$ is a linear projection with the range $M$ and the kernel $N$. By part 1 it is bounded.
:::

The norm of the projection depends on the angle between $M$ and $N$. Let $M$ be the first axis of $\mathbb{R}^2$ with the Euclidean norm, and $N$ the line at the angle $30^\circ$ to it. The projection onto $M$ along $N$ is $P(x, y) = (x - \sqrt{3} \, y, 0)$, and $\lVert P \rVert = 2$, attained at $v = (\frac12, -\frac{\sqrt3}{2})$, as @fig:omap-projection shows. As the angle shrinks, the norm grows without bound.

::: figure fig:omap-projection {fig=n7-omap-projection width=0.55}
The projection $P$ of $\mathbb{R}^2$ onto the line $M$ along the line $N$ at the angle $30^\circ$. The unit vector $v$ goes to $P v = (2, 0)$, so $\lVert P \rVert = 2$.
:::

For an example in a Banach space, let $M$ and $N$ be the even and the odd functions in $C[-1, 1]$. Both are closed, $M \cap N = \{0\}$, and $f(x) = \frac12 \big( f(x) + f(-x) \big) + \frac12 \big( f(x) - f(-x) \big)$. The projection onto $M$ along $N$ has norm $1$.

In a Hilbert space each closed subspace $M$ is complemented, by the orthogonal projection $P_M$ of @prop:hilb-projection-operator, with the complement $M^\perp$ and $\lVert P_M \rVert = 1$. In a Banach space each subspace of finite dimension is complemented (@prop:hahn-finite-complemented), and so is each closed subspace of finite codimension (@prop:bsp-finite-codim). Chapter 1 projected $c$ onto $c_0$. In the larger space $\ell^\infty$ no projection onto $c_0$ is bounded. Phillips proved this in 1940: $c_0$ is not complemented in $\ell^\infty$ [@phillips1940]. We omit the proof, which [@albiackalton2016, Chapter 2] gives.

::: check chk:omap-complemented
1. In $\mathbb{R}^2$ with the norm $\lVert \cdot \rVert_\infty$, find the norm of the projection onto the first axis along the line $y = 2 x$.
2. Let $P$ be a bounded projection. Show that $I - P$ is a bounded projection whose range is the kernel of $P$.
3. Where does the proof of part 1 of @thm:omap-complemented use that $X$ is complete?
:::
