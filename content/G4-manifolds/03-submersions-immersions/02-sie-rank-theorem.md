---
title: The rank theorem
---

A linear map of rank $r$ is, in suitable bases, the map $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^r, 0, \dots, 0)$. The rank theorem says the same for a smooth map of constant rank $r$, with charts in place of bases. Its proof is the inverse function theorem of N2, used twice.

## The statement

::: theorem thm:sie-rank-theorem (Rank theorem) {lean="none: Mathlib has no constant rank theorem"}
Let $F \colon M \to N$ be a smooth map between manifolds of the dimensions $m$ and $n$, of constant rank $r$ on a neighbourhood of a point $p$. Then there are a chart $(U, \varphi)$ of $M$ at $p$ and a chart $(V, \psi)$ of $N$ at $F(p)$ with $F(U) \subseteq V$ and
$$ \psi \circ F \circ \varphi^{-1}(x^1, \dots, x^r, x^{r+1}, \dots, x^m) = (x^1, \dots, x^r, 0, \dots, 0) . $$ {#eq:sie-rank-form}
:::

The theorem is the **rank theorem**, also called the constant rank theorem. In the charts of @eq:sie-rank-form, the level sets of $F$ near $p$ are the slices where $x^1, \dots, x^r$ are fixed, and the image of $U$ is the slice where the last $n - r$ coordinates vanish. The hypothesis of constant rank matters. The map $F(x, y) = (x^2, y)$ of @chk:sie-rank has rank $1$ on the line $x = 0$ and rank $2$ elsewhere. The image of each neighbourhood of $(0, 0)$ lies in the half plane $x \ge 0$ and contains points with $x > 0$ near $(0, 0)$, so it is not a piece of a line and not an open set. So no charts give either form @eq:sie-rank-form with $r = 1$ or $r = 2$.

## The proof

The plan has four steps. We first work in charts and reorder coordinates, so that an $r \times r$ block of the Jacobian matrix is invertible. Then a change of coordinates in $M$, from the inverse function theorem, makes the first $r$ components of $F$ equal to $x^1, \dots, x^r$. Then the constant rank forces the other components to depend only on $x^1, \dots, x^r$. Last, a change of coordinates in $N$ removes them.

::: proof
*Step 1: reduce to $\mathbb{R}^m$ and $\mathbb{R}^n$.* Take charts at $p$ and $F(p)$ and replace $F$ by its local representative. So $F$ is a smooth map from an open set $W_0 \subseteq \mathbb{R}^m$ to $\mathbb{R}^n$, with $p = \mathbf{0}$, $F(\mathbf{0}) = \mathbf{0}$ and $\operatorname{rank} DF = r$ on $W_0$. The matrix $DF(\mathbf{0})$ has an invertible $r \times r$ submatrix. After we reorder the coordinates of $\mathbb{R}^m$ and of $\mathbb{R}^n$, which are linear charts, it is the upper left block. Write points of $\mathbb{R}^m$ as $(\mathbf{x}, \mathbf{y})$ with $\mathbf{x} \in \mathbb{R}^r$ and $\mathbf{y} \in \mathbb{R}^{m-r}$, and write $F = (Q, R)$ with $Q$ the first $r$ components. Then the matrix $\partial Q / \partial \mathbf{x}$ is invertible at $\mathbf{0}$.

*Step 2: straighten $Q$.* Let $\varphi(\mathbf{x}, \mathbf{y}) = \big( Q(\mathbf{x}, \mathbf{y}), \mathbf{y} \big)$ on $W_0$. Its Jacobian matrix at $\mathbf{0}$ is
$$ D\varphi(\mathbf{0}) = \begin{pmatrix} \partial Q / \partial \mathbf{x} & \partial Q / \partial \mathbf{y} \\ 0 & I_{m-r} \end{pmatrix} , $$
which is invertible. By the inverse function theorem (@thm:inverse-function), $\varphi$ maps an open set $U_0 \ni \mathbf{0}$ diffeomorphically onto an open set $W \ni \mathbf{0}$. So $\varphi$ is a chart of $\mathbb{R}^m$ near $\mathbf{0}$. Its inverse has the form $\varphi^{-1}(\mathbf{u}, \mathbf{y}) = \big( A(\mathbf{u}, \mathbf{y}), \mathbf{y} \big)$ with $Q\big( A(\mathbf{u}, \mathbf{y}), \mathbf{y} \big) = \mathbf{u}$. Hence
$$ F \circ \varphi^{-1}(\mathbf{u}, \mathbf{y}) = \big( \mathbf{u}, \tilde{R}(\mathbf{u}, \mathbf{y}) \big) , \qquad \tilde{R}(\mathbf{u}, \mathbf{y}) = R\big( A(\mathbf{u}, \mathbf{y}), \mathbf{y} \big) . $$

*Step 3: use the constant rank.* The Jacobian matrix of $F \circ \varphi^{-1}$ is
$$ \begin{pmatrix} I_r & 0 \\ \partial \tilde{R} / \partial \mathbf{u} & \partial \tilde{R} / \partial \mathbf{y} \end{pmatrix} . $$
By the chain rule it is $DF$ times the invertible matrix $D\varphi^{-1}$, so its rank is $r$ on $W$. Row operations with the first $r$ rows clear the block $\partial \tilde{R} / \partial \mathbf{u}$ and do not change the rank. So the rank is $r + \operatorname{rank}(\partial \tilde{R} / \partial \mathbf{y})$, and $\partial \tilde{R} / \partial \mathbf{y} = 0$ on $W$. Shrink $W$ to a product $W' \times W''$ of open balls about $\mathbf{0}$. Along each segment in the $\mathbf{y}$-directions $\tilde{R}$ is constant, so $\tilde{R}(\mathbf{u}, \mathbf{y}) = S(\mathbf{u})$ with $S(\mathbf{u}) = \tilde{R}(\mathbf{u}, \mathbf{0})$, a smooth map on $W'$.

*Step 4: straighten $S$.* Let $\psi(\mathbf{v}, \mathbf{w}) = \big( \mathbf{v}, \mathbf{w} - S(\mathbf{v}) \big)$ on the open set $V = W' \times \mathbb{R}^{n-r}$ of $\mathbb{R}^n$. It is a diffeomorphism of $V$ onto itself, with the inverse $(\mathbf{v}, \mathbf{w}) \mapsto \big( \mathbf{v}, \mathbf{w} + S(\mathbf{v}) \big)$, so it is a chart. For $(\mathbf{u}, \mathbf{y}) \in W' \times W''$ the point $F \circ \varphi^{-1}(\mathbf{u}, \mathbf{y}) = \big( \mathbf{u}, S(\mathbf{u}) \big)$ lies in $V$, and
$$ \psi \circ F \circ \varphi^{-1}(\mathbf{u}, \mathbf{y}) = \big( \mathbf{u}, S(\mathbf{u}) - S(\mathbf{u}) \big) = (\mathbf{u}, \mathbf{0}) . $$
Let $Z \subseteq \mathbb{R}^n$ be the image of the chart of $N$ at $F(p)$ from Step 1. The points $F \circ \varphi^{-1}(\mathbf{u}, \mathbf{y})$ lie in $V \cap Z$, and $\psi$ restricted to the open set $V \cap Z$ is still a chart. With $U = \varphi^{-1}(W' \times W'')$, composed with the first charts, this is @eq:sie-rank-form.
:::

## Immersions and submersions

An immersion has the constant rank $m$, and a submersion the constant rank $n$. So the theorem applies to them with no extra hypothesis, and gives their local forms.

::: corollary cor:sie-local-forms (Local forms of immersions and submersions) {lean="none: the proof needs the inverse function theorem for manifolds, which Mathlib does not have"}
Let $F \colon M \to N$ be smooth, with $m = \dim M$ and $n = \dim N$, and let $p \in M$.

1. If $F$ is an immersion at $p$, there are charts at $p$ and $F(p)$ in which $F$ is $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^m, 0, \dots, 0)$.
2. If $F$ is a submersion at $p$, there are charts at $p$ and $F(p)$ in which $F$ is $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^n)$.
:::

::: proof
By @prop:sie-rank-semicontinuous, $F$ has the rank $m$, or $n$, on a neighbourhood of $p$, the largest possible. Apply @thm:sie-rank-theorem with $r = m$, or $r = n$. For $r = n$ there are no zeros to append.
:::

@fig:sie-normal-forms draws both forms. On the left, a curve $c(s) = (s, 0.5\sin 1.5s)$ in the plane, and the chart $\psi(x, y) = \big( x, y - 0.5\sin(1.5x) \big)$ of Step 4, which makes it the axis $y = 0$. On the right, the submersion $F(x, y) = y - 0.4x^2$, whose level curves are parabolas, and the chart $\varphi(x, y) = (x, y - 0.4x^2)$ of Step 2, in which $F$ is the projection $(u, v) \mapsto v$ and the level curves are horizontal lines.

::: figure fig:sie-normal-forms {fig=g4-sie-normal-forms width=1.0}
The local forms of @cor:sie-local-forms. (a) The immersion $c(s) = (s, 0.5\sin 1.5s)$ with a grid of the chart $\psi$, whose horizontal lines follow the curve. (b) The same grid after $\psi$: the curve is the axis. (c) The level curves of the submersion $F(x, y) = y - 0.4x^2$, with $F = 0$ in bold. (d) After the chart $\varphi$, the level curves are horizontal lines.
:::

For $m = n$ both cases are the inverse function theorem: an immersion or a submersion between manifolds of the same dimension is a local diffeomorphism. The rank theorem also gives a level set theorem for maps of constant rank. If $F$ has constant rank $r$ on $M$, then in the charts of @eq:sie-rank-form each level set $F^{-1}(q)$ meets $U$ in a slice of dimension $m - r$. @sec:sie-level-sets uses this with $r = n$.

::: check chk:sie-rank-theorem
1. Write $F(x, y) = x + y^2$ on $\mathbb{R}^2$ in the form $(u, v) \mapsto u$ by a chart of the form $\varphi(x, y) = (x + y^2, y)$. What is $\varphi^{-1}$?
2. The map $F(x, y) = (x + y, (x + y)^2)$ has constant rank $1$. Find the map $S$ of Step 3 at the point $(0, 0)$.
3. Why does the theorem fail for $F(x) = x^3$ at $0$, with $m = n = 1$?
:::
