---
title: The eigenvalues
---

The definition counts walks of length 2. The adjacency matrix counts them too (@thm:walks), so the definition becomes one matrix equation.

::: theorem thm:srg-matrix-equation (The matrix equation) {lean="none: this library has only the equation for a strongly regular graph, not the converse"}
A graph $G$ that is neither complete nor without edges is strongly regular with the parameters $(n, k, a, c)$ if and only if its adjacency matrix $A$ satisfies
$$ A^2 = kI + aA + c(J - I - A) . $$ {#eq:srg-matrix}
:::

::: proof
The entry of $A^2$ at $(u, v)$ is the number of walks of length 2 from $u$ to $v$. For $u = v$ this is the degree of $u$. For $u \ne v$ it is the number of common neighbours of $u$ and $v$. The matrix $J - I - A$ is the adjacency matrix of the complement. So on the right side, the entry at $(u, u)$ is $k$, the entry at an adjacent pair is $a$, and the entry at a nonadjacent pair is $c$. So the two sides agree exactly when the three conditions of @def:srg-strongly-regular hold.
:::

Since $G$ is $k$-regular, $A\mathbf 1 = k\mathbf 1$, and $k$ is an eigenvalue. The equation fixes the others.

::: theorem thm:srg-three-eigenvalues (Three eigenvalues) {lean="none: Mathlib has the matrix equation of a strongly regular graph as `IsSRGWith.matrix_eq`, but not the eigenvalues that follow from it"}
Let $G$ be a connected strongly regular graph with the parameters $(n, k, a, c)$. Then $G$ has exactly three distinct eigenvalues: $k$ with multiplicity 1, and the two roots $r > s$ of
$$ x^2 - (a - c)x - (k - c) = 0 . $$ {#eq:srg-quadratic}
Thus $r$ and $s$ are $\frac12\big((a - c) \pm \sqrt{\Delta}\big)$ with $\Delta = (a - c)^2 + 4(k - c)$.
:::

::: proof
By @prop:gmx-perron-graph, $k$ is a simple eigenvalue, and its eigenspace is spanned by $\mathbf 1$. Since $A$ is symmetric, it has an orthogonal basis of eigenvectors (@thm:spectral-real), and every vector $\mathbf x$ of the basis except $\mathbf 1$ is orthogonal to $\mathbf 1$. So $J\mathbf x = \mathbf 0$. Let $A\mathbf x = \theta\mathbf x$. Apply @eq:srg-matrix to $\mathbf x$:
$$ \theta^2\mathbf x = k\mathbf x + a\theta\mathbf x - c\mathbf x - c\theta\mathbf x . $$
Since $\mathbf x \ne \mathbf 0$, $\theta^2 - (a - c)\theta - (k - c) = 0$, and $\theta$ is $r$ or $s$. Since $a < k$ and $c \le k$, $\Delta > 0$ and $r \ne s$. If only one of $r$ and $s$ occurs, then $G$ has exactly two distinct eigenvalues and is complete by @exr:gmx-three-eigenvalues. This is false, so both occur.
:::

Let $f$ and $g$ be the multiplicities of $r$ and $s$. Two linear equations fix them. There are $n$ eigenvalues in all, and their sum is the trace of $A$, which is 0:
$$ 1 + f + g = n , \qquad k + fr + gs = 0 . $$
We solve, with $r - s = \sqrt\Delta$ and $r + s = a - c$.

::: theorem thm:srg-multiplicities (The multiplicities) {lean="none: rests on thm:srg-three-eigenvalues and a count with traces"}
The eigenvalues $r$ and $s$ of @thm:srg-three-eigenvalues have the multiplicities
$$ f, \ g = \frac12\left( (n - 1) \mp \frac{2k + (n - 1)(a - c)}{\sqrt\Delta} \right) . $$ {#eq:srg-multiplicities}
:::

::: proof
From the two equations, $f(r - s) = -k - (n - 1)s$ and $g(r - s) = k + (n - 1)r$. Put $s = \frac12(a - c - \sqrt\Delta)$ and $r = \frac12(a - c + \sqrt\Delta)$, and divide by $\sqrt\Delta$.
:::

For the Petersen graph, @eq:srg-quadratic is $x^2 + x - 2 = 0$, so $r = 1$ and $s = -2$. Then $\Delta = 9$, and @eq:srg-multiplicities gives $f = \frac12(9 + 3/3) = 5$ and $g = 4$. The spectrum is $3^1\, 1^5\, (-2)^4$, the spectrum given in @sec:gmx-matrices. The table lists the spectra of the examples, each written as $k^1\, r^f\, s^g$.

| graph | $(n, k, a, c)$ | $r^f$ | $s^g$ |
| --- | --- | --- | --- |
| $C_5$ | $(5, 2, 0, 1)$ | $\big(\frac{-1 + \sqrt5}{2}\big)^2$ | $\big(\frac{-1 - \sqrt5}{2}\big)^2$ |
| $K_{3,3}$ | $(6, 3, 0, 3)$ | $0^4$ | $(-3)^1$ |
| rook's graph, $3 \times 3$ | $(9, 4, 1, 2)$ | $1^4$ | $(-2)^4$ |
| Petersen | $(10, 3, 0, 1)$ | $1^5$ | $(-2)^4$ |
| $T(5)$ | $(10, 6, 3, 4)$ | $1^4$ | $(-2)^5$ |
| $P(13)$ | $(13, 6, 2, 3)$ | $\big(\frac{-1 + \sqrt{13}}{2}\big)^6$ | $\big(\frac{-1 - \sqrt{13}}{2}\big)^6$ |
| Clebsch | $(16, 5, 0, 2)$ | $1^{10}$ | $(-3)^5$ |
| Hoffman-Singleton | $(50, 7, 0, 1)$ | $2^{28}$ | $(-3)^{21}$ |

The graph $P(13)$ comes in @sec:srg-paley, and the Hoffman-Singleton graph in @sec:srg-moore. The general rook's graph and $T(m)$ are in @exr:srg-families-spectra.

The converse of @thm:srg-three-eigenvalues holds too. A connected regular graph with exactly three distinct eigenvalues is strongly regular (@exr:srg-converse). So the strongly regular graphs are the connected regular graphs with the fewest eigenvalues after the complete graphs.

::: check chk:srg-eigenvalues
1. Find the eigenvalues and their multiplicities for the rook's graph of the $4 \times 4$ board, with the parameters $(16, 6, 2, 2)$.
2. Check @eq:srg-matrix for $C_5$ at the entry of two nonadjacent vertices.
3. Find $\operatorname{tr} A^2$ from the spectrum of the Petersen graph, and compare it with @eq:gmx-traces.
:::
