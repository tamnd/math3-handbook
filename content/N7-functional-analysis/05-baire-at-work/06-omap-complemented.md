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

Part 1 needs the closed kernel. Let $X$ be a Banach space of infinite dimension, let $\varphi$ be an unbounded linear functional on $X$ as in @exr:bop-unbounded-functional, and choose $x_0$ with $\varphi(x_0) = 1$. Then $P x = \varphi(x) x_0$ has $P^2 x = \varphi(x) \varphi(x_0) x_0 = P x$, and its range is the closed line through $x_0$. Its kernel is the kernel of $\varphi$, which is not closed. And $P$ is not bounded, since $\lVert P x \rVert = |\varphi(x)| \, \lVert x_0 \rVert$.

The norm of the projection depends on the angle between $M$ and $N$. Let $M$ be the first axis of $\mathbb{R}^2$ with the Euclidean norm, and $N$ the line at the angle $30^\circ$ to it. The projection onto $M$ along $N$ is $P(x, y) = (x - \sqrt{3} \, y, 0)$, and $\lVert P \rVert = 2$, attained at $v = (\frac12, -\frac{\sqrt3}{2})$, as @fig:omap-projection shows. For an angle $\theta$ with $0 < \theta < \frac{\pi}{2}$, let $N$ be the line through $(\cos \theta, \sin \theta)$. The projection onto $M$ along $N$ is $P(x, y) = (x - y \cot \theta, 0)$, and by the Cauchy-Schwarz inequality
$$ \lVert P \rVert = \sqrt{1 + \cot^2 \theta} = \frac{1}{\sin \theta} , $$ {#eq:omap-angle}
with equality at $(\sin \theta, -\cos \theta)$. As the angle shrinks to $0$, the norm grows without bound.

::: figure fig:omap-projection {fig=n7-omap-projection width=0.55}
The projection $P$ of $\mathbb{R}^2$ onto the line $M$ along the line $N$ at the angle $30^\circ$. The unit vector $v$ goes to $P v = (2, 0)$, so $\lVert P \rVert = 2$.
:::

For an example in a Banach space, let $M$ and $N$ be the even and the odd functions in $C[-1, 1]$. Both are closed, $M \cap N = \{0\}$, and $f(x) = \frac12 \big( f(x) + f(-x) \big) + \frac12 \big( f(x) - f(-x) \big)$. The projection onto $M$ along $N$ has norm $1$, since $\frac12 |f(x) + f(-x)| \le \lVert f \rVert_\infty$, with equality for $f = 1$.

In a Hilbert space each closed subspace $M$ is complemented, by the orthogonal projection $P_M$ of @prop:hilb-projection-operator, with the complement $M^\perp$ and $\lVert P_M \rVert = 1$. Conversely, a projection $P$ on a Hilbert space with $\lVert P \rVert \le 1$ is orthogonal. Let $m$ be in its range and $n$ in its kernel. For each real $t$, $P(m + t n) = m$, so
$$ \lVert m \rVert^2 \le \lVert m + t n \rVert^2 = \lVert m \rVert^2 + 2 t \langle m, n \rangle + t^2 \lVert n \rVert^2 . $$
This quadratic in $t$ has its least value at $t = 0$, so its derivative $2 \langle m, n \rangle$ at $0$ is $0$. In the plane this agrees with @eq:omap-angle, where $\lVert P \rVert = 1$ only for $\theta = \frac{\pi}{2}$.

In a Banach space each subspace of finite dimension is complemented (@prop:hahn-finite-complemented), and so is each closed subspace of finite codimension (@prop:bsp-finite-codim). Chapter 1 projected $c$ onto $c_0$. In the larger space $\ell^\infty$ no projection onto $c_0$ is bounded. Phillips proved this in 1940: $c_0$ is not complemented in $\ell^\infty$ [@phillips1940]. We omit the proof, which [@albiackalton2016, Chapter 2] gives.

## All complements are isomorphic

A closed subspace can have many closed complements, but the bounded inverse theorem shows that they are all isomorphic. Let $X = M + N$ with $M$ and $N$ closed and $M \cap N = \{0\}$. The map $J n = [n]$ from $N$ to the quotient $X / M$ is linear and bounded, with $\lVert [n] \rVert \le \lVert n \rVert$. It is one to one, since $[n] = 0$ means $n \in M \cap N$. It is onto, since $[m + n] = [n]$. Both $N$ and $X / M$ are Banach spaces (@thm:bsp-quotient-banach), so $J$ is an isomorphism by @thm:omap-bounded-inverse. So each closed complement of $M$ is isomorphic to $X / M$. In the example of @fig:omap-projection, the norm of $[n]$ is the distance from $n$ to $M$, and $\lVert J^{-1} \rVert = 1 / \sin \theta$ again.

::: check chk:omap-complemented
1. In $\mathbb{R}^2$ with the norm $\lVert \cdot \rVert_\infty$, find the norm of the projection onto the first axis along the line $y = 2 x$.
2. Let $P$ be a bounded projection. Show that $I - P$ is a bounded projection whose range is the kernel of $P$.
3. Where does the proof of part 1 of @thm:omap-complemented use that $X$ is complete?
:::
