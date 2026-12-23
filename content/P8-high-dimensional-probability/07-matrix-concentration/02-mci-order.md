---
title: The order of symmetric matrices
---

To say that one matrix is at most another one, we compare the quadratic forms.

::: definition def:mci-loewner (Loewner order)
Let $A$ and $B$ be symmetric $n \times n$ matrices. We write $A \preceq B$ when $B - A$ is [[positive-semidefinite|positive semidefinite]], that is, $\langle x, Ax \rangle \le \langle x, Bx \rangle$ for every $x \in \mathbb{R}^n$. This is the **Loewner order**.
:::

It is a partial order: if $A \preceq B$ and $B \preceq A$, then all eigenvalues of $B - A$ are $0$, and $A = B$. For $n \ge 2$ it is not total. @fig:mci-cone shows the set $0 \preceq X \preceq B$ for $n = 2$. The matrices with $X \succeq 0$ form a cone, and the ones with $X \preceq B$ a cone that opens downwards.

::: figure fig:mci-cone {fig=p8-mci-cone width=0.85 panels=2}
Symmetric matrices with the rows $(z + x, y)$ and $(y, z - x)$ as points $(x, y, z)$. (a) The cone $z \ge \sqrt{x^2 + y^2}$ of the positive semidefinite matrices. (b) The part between $0$ and the matrix $B$, the upper dot. Its two cones meet in the dashed ellipse.
:::

::: lemma lem:mci-order-rules (Rules for the order)
Let $A$ and $B$ be symmetric $n \times n$ matrices.

1. If $A \preceq B$ and $C$ is an $m \times n$ matrix, then $CAC^{\mathsf T} \preceq CBC^{\mathsf T}$.
2. If $A \preceq B$, then the $k$-th largest eigenvalue of $A$ is at most that of $B$, for each $k$.
3. If $f \le g$ on an interval with all eigenvalues of $A$, then $f(A) \preceq g(A)$.
4. If $A \preceq B$ and $P \succeq 0$, then $\operatorname{tr}(PA) \le \operatorname{tr}(PB)$.
:::

::: proof
1. $\langle x, C(B - A)C^{\mathsf T} x \rangle = \langle C^{\mathsf T} x, (B - A) C^{\mathsf T} x \rangle \ge 0$.
2. This is @cor:man-weyl for $B = A + (B - A)$, where $\lambda_{\min}(B - A) \ge 0$.
3. The matrix $g(A) - f(A)$ has the eigenvalues $g(\lambda_i) - f(\lambda_i) \ge 0$.
4. The trace of $PD$ with $D = B - A$ is that of $P^{1/2} D P^{1/2}$, which is positive semidefinite by part 1.
:::

Rule 3 turns an inequality for numbers into one for matrices with the same $A$ on both sides. The next rule has two matrices, but it speaks only of the trace.

::: proposition prop:mci-trace-monotone (Monotone trace functions) {lean="none: not in Mathlib"}
Let $f$ be increasing on an interval that contains all eigenvalues of $A$ and $B$. If $A \preceq B$, then $\operatorname{tr} f(A) \le \operatorname{tr} f(B)$.
:::

The proof is @exr:mci-trace-monotone. Without the trace the statement is false, also for a function as harmless as the square.

::: example ex:mci-square (The square does not keep the order)
Let $P = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ and $Q = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$. Then $Q - P = \operatorname{diag}(1, 0)$, so $0 \preceq P \preceq Q$. But
$$ Q^2 - P^2 = \begin{bmatrix} 5 & 3 \\ 3 & 2 \end{bmatrix} - \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} = \begin{bmatrix} 3 & 1 \\ 1 & 0 \end{bmatrix} $$
has the determinant $-1$ and the eigenvalues $(3 \pm \sqrt{13})/2$. One of them is $-0.303$.
:::

A function $f$ on an interval is an **operator monotone function** when $A \preceq B$ gives $f(A) \preceq f(B)$ for symmetric matrices of every size with eigenvalues in the interval.

::: theorem thm:mci-log-monotone (Inverse and logarithm)
Let $A$ be positive definite and $A \preceq B$. Then $B$ is positive definite, and
$$ B^{-1} \preceq A^{-1} , \qquad \log A \preceq \log B . $$ {#eq:mci-log-monotone}
:::

::: proof
For $x \ne 0$ we have $\langle x, Bx \rangle \ge \langle x, Ax \rangle > 0$. By rule 1 with $C = B^{-1/2}$, the matrix $D = B^{-1/2} A B^{-1/2}$ satisfies $D \preceq I$. So the eigenvalues of $D$ are in $(0, 1]$, those of $D^{-1} = B^{1/2} A^{-1} B^{1/2}$ are at least $1$, and $I \preceq D^{-1}$. Rule 1 with $C = B^{-1/2}$ again gives $B^{-1} \preceq A^{-1}$.

The logarithm is a mean of inverses. For a number $a > 0$
$$ \log a = \int_0^\infty \Big( \frac{1}{1 + s} - \frac{1}{a + s} \Big) \, ds , $$ {#eq:mci-log-integral}
since the integral up to $R$ is $\log(1 + R) - \log(a + R) + \log a$. With $a$ replaced by the eigenvalues of $A$ this becomes $\log A = \int_0^\infty \big( (1 + s)^{-1} I - (A + sI)^{-1} \big) \, ds$, entry by entry. For each $s \ge 0$ we have $A + sI \preceq B + sI$, and the first part gives $-(A + sI)^{-1} \preceq -(B + sI)^{-1}$. So for each $x$ the integrand of $\langle x, (\log A) x \rangle$ is at most that of $\langle x, (\log B) x \rangle$.
:::

::: figure fig:mci-monotone {fig=p8-mci-monotone width=0.85 panels=2}
The least eigenvalue of $f(Q_s) - f(P)$ against $s$, for $Q_s = P + s \operatorname{diag}(1, \frac1{20})$ and $P$ with the rows $(2, 1)$ and $(1, 1)$. (a) $f(x) = e^x$, solid, and $f(x) = x^2$, dashed. (b) $f(x) = \log x$, solid, and $f(x) = -1/x$, dashed.
:::

In panel (a) of @fig:mci-monotone the two curves go below $0$, although $P \preceq Q_s$. The exponential function is increasing and convex, but it is not operator monotone. So from $X \preceq Y$ we may pass to the logarithms, but to the exponentials only under a trace.

::: check chk:mci-order
1. Find two symmetric $2 \times 2$ matrices $A$ and $B$ with neither $A \preceq B$ nor $B \preceq A$.
2. Let $A \preceq B$. Is $\operatorname{tr} A^3 \le \operatorname{tr} B^3$? Is $\operatorname{tr} A^2 \le \operatorname{tr} B^2$?
3. For which symmetric $A$ does $A \preceq \lVert A \rVert I$ hold, and for which $I + A \preceq e^A$?
:::
