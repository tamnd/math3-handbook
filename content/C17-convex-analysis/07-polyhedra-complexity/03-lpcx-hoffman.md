---
title: Hoffman's bound
---

For the half line $x \le 0$ in $\mathbb{R}$, a point $x > 0$ has the distance $x$ to the set, and it violates the inequality by $x$. The two numbers agree. Now take two half planes whose boundary lines meet at a small angle. A point near the corner but outside both half planes violates each inequality only a little, but it can be far from their intersection. How far, compared with the violation?

For a vector $r$, the vector $r_+$ has the entries $\max(r_i, 0)$. So $\lVert (A x - b)_+ \rVert$ measures how much $x$ violates $A x \le b$. For a matrix $M$ with linearly independent rows, $\sigma_{\min}(M) = \min \{ \lVert M^{\mathsf T} \mu \rVert : \lVert \mu \rVert = 1 \} > 0$ is its smallest singular value.

::: definition def:lpcx-hoffman (Hoffman's number) {lean="none: singular values of submatrices are not set up in Mathlib for this use"}
For $A \ne 0$, Hoffman's number is
$$ H(A) = \max \Bigl\{ \frac{1}{\sigma_{\min}(A_J)} : J \subseteq [m] \text{ nonempty, rows of } A_J \text{ independent} \Bigr\} , $$
and $H(0) = 0$. The bound below is **Hoffman's error bound**.
:::

A zero row lies in no independent set, so it does not change $H(A)$. The number depends on $A$ only, and not on $b$.

::: theorem thm:lpcx-hoffman (Hoffman's bound) {lean="none: singular values of submatrices are not set up in Mathlib for this use"}
Let $P = \{ z : A z \le b \}$ be nonempty. Then for each $x \in \mathbb{R}^n$
$$ d(x, P) \le H(A) \, \lVert (A x - b)_+ \rVert . $$ {#eq:lpcx-hoffman}
:::

::: proof
If $A x \le b$, both sides are $0$. Otherwise let $y$ be the nearest point of $P$ to $x$ (@thm:cvxs-projection), so $x \ne y$. By part (2) of @thm:cvxs-projection, $(x - y)^{\mathsf T} z \le (x - y)^{\mathsf T} y$ for all $z \in P$. By @thm:lpcx-affine-farkas there is $\lambda \ge 0$ with $A^{\mathsf T} \lambda = x - y$ and $b^{\mathsf T} \lambda \le (x - y)^{\mathsf T} y = \lambda^{\mathsf T} A y$. So $\lambda^{\mathsf T}(b - A y) \le 0$. Each term $\lambda_i (b_i - a_i^{\mathsf T} y)$ is $\ge 0$, so all are $0$, and $\lambda_i > 0$ only for $i \in I(y)$. By @lem:cvxs-caratheodory-cone, $x - y = \sum_{i \in J} \mu_i a_i = A_J^{\mathsf T} \mu$ with $\mu \ge 0$, $J \subseteq I(y)$ and the rows of $A_J$ independent. Since $x \ne y$, $J$ is not empty. For $i \in J$, $a_i^{\mathsf T} y = b_i$, so
$$ \lVert x - y \rVert^2 = \sum_{i \in J} \mu_i \, a_i^{\mathsf T}(x - y) = \sum_{i \in J} \mu_i (a_i^{\mathsf T} x - b_i) \le \lVert \mu \rVert \, \lVert (A x - b)_+ \rVert . $$
Also $\lVert x - y \rVert = \lVert A_J^{\mathsf T} \mu \rVert \ge \sigma_{\min}(A_J) \lVert \mu \rVert$. Together, $\lVert x - y \rVert \le \lVert (A x - b)_+ \rVert / \sigma_{\min}(A_J) \le H(A) \lVert (A x - b)_+ \rVert$.
:::

The proof gives more: only the rows of one independent set $J$ of tight rows at the nearest point enter.

::: example ex:lpcx-wedge (A thin wedge)
Let $0 < \theta \le \pi/2$, $a_1 = (-\sin \theta, \cos \theta)$, $a_2 = (0, -1)$ and $b = 0$. Then $P$ is the wedge between the rays of the angles $0$ and $\theta$. The rows $a_1$ and $a_2$ have the Gram matrix with the entries $1$ and $-\cos \theta$, and its eigenvalues are $1 \pm \cos \theta$. So $\sigma_{\min}(A) = \sqrt{1 - \cos \theta} = \sqrt2 \sin(\theta/2)$, and the sets $J$ with one row give $1$. So $H(A) = 1/(\sqrt2 \sin(\theta/2))$. Take $x = -t(\cos(\theta/2), \sin(\theta/2))$ with $t > 0$. Each point $z$ of $P$ makes an angle at most $\theta/2$ with the bisector, so $x^{\mathsf T} z \le 0$, and the nearest point is $0$. So $d(x, P) = t$. Both residuals equal $t \sin(\theta/2)$, so $\lVert (A x)_+ \rVert = \sqrt2 \, t \sin(\theta/2)$ and equality holds in @eq:lpcx-hoffman. For $\theta = \pi/18$ we get $H(A) = 8.113$ (@fig:lpcx-hoffman).
:::

::: figure fig:lpcx-hoffman {fig=c17-lpcx-hoffman width=0.7}
(a) The wedge of the angle $\theta = \pi/18$ and the point $x$ at the distance $t = 1$ from it. (b) The square around $x$, enlarged. The two dashed segments from $x$ to the boundary lines have the length $\sin(\theta/2) = 0.087$, and they are the two residuals. The distance is $8.113$ times the norm of the residual vector.
:::

The bound needs linear inequalities. Let $S$ be the set of the $x \in \mathbb{R}^2$ with $x_1^2 + (x_2 - 1)^2 \le 1$ and $x_2 \le 0$. The disk touches the line at $0$, so $S = \{ 0 \}$. At $x = (t, 0)$ the first inequality is violated by $t^2$, and the second holds. The distance is $t$, so the ratio of the distance to the violation is $1/t$, and no constant bounds it as $t \to 0$.

::: check chk:lpcx-hoffman
1. Compute $H(A)$ for the rows $(1, 0)$ and $(1, 1)$.
2. For $P = \{ x \in \mathbb{R}^2 : x_1 \le 0, \ x_2 \le 0 \}$ and $x = (3, 4)$, compare $d(x, P)$ with $\lVert (A x - b)_+ \rVert$.
3. Why does $b$ not enter $H(A)$, although $P$ depends on $b$?
:::
