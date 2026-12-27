---
title: Comparison
---

## Quasilinear equations

::: definition def:eql-quasilinear (Quasilinear elliptic equations)
A **quasilinear elliptic equation** is linear in the second derivatives, with coefficients that may depend on the solution and its gradient. We study
$$ Qu = - \sum_{i,j=1}^n a_{ij}(\nabla u) \, \partial_{ij} u = 0 , $$ {#eq:eql-quasilinear}
where $a_{ij} = a_{ji} \in C^\infty(\mathbb{R}^n)$ and the matrix $(a_{ij}(p))$ is positive definite for each $p \in \mathbb{R}^n$.
:::

The general form is $-\sum a_{ij}(x, u, \nabla u) \, \partial_{ij} u + b(x, u, \nabla u) = 0$. The form @eq:eql-quasilinear has two examples that we need.

- The minimal surface equation, with $a_{ij}(p) = \delta_{ij} - \frac{p_i p_j}{1 + |p|^2}$.
- The equation $\operatorname{div} \nabla G(\nabla u) = 0$ for a density $G \in C^\infty(\mathbb{R}^n)$ whose matrix $D^2 G(p)$ is positive definite for each $p$. Here $a_{ij} = \partial_{ij} G$ (@eq:edg-nondivergence).

We do not ask for one constant $a_0 > 0$ that serves all $p$. The definition gives this only for bounded $p$: if $|p| \le K$, then the eigenvalues of $(a_{ij}(p))$ lie between two positive numbers that depend on $K$, because they are continuous functions of $p$ on a compact set. This is why a bound for the slope is so valuable.

Each affine function $l(x) = \alpha + \beta \cdot x$ solves $Ql = 0$, and if $u$ is a solution, then so are $u + \alpha$ and the translates $u(\cdot + \tau)$. These three facts carry @sec:eql-boundary-gradient and @sec:eql-interior-gradient.

## Two solutions

The equation is not linear, so the difference of two solutions does not solve the same equation. But it solves *a* linear equation.

::: theorem thm:eql-comparison (Comparison for quasilinear equations)
Let $Q$ be as in @def:eql-quasilinear, and let $u, v \in C^2(U)$ satisfy $Qu \le Qv$ in $U$.

1. If $u$ and $v$ are continuous on $\bar U$ and $u \le v$ on $\partial U$, then $u \le v$ in $U$.
2. If $U$ is connected, $u \le v$ in $U$ and $u(x_1) = v(x_1)$ for some $x_1 \in U$, then $u = v$ in $U$.
:::

::: proof
*The linear equation.* Let $w = u - v$. By the fundamental theorem of calculus
$$ a_{ij}(\nabla u) - a_{ij}(\nabla v) = \sum_{k=1}^n \partial_k w \int_0^1 \partial_{p_k} a_{ij} \big( \nabla v + s \nabla w \big) \, ds . $$
So $Qu - Qv = - \sum a_{ij}(\nabla u) \, \partial_{ij} w - \sum \big( a_{ij}(\nabla u) - a_{ij}(\nabla v) \big) \, \partial_{ij} v$ is equal to
$$ Lw = - \sum_{i,j} a_{ij}(\nabla u) \, \partial_{ij} w + \sum_k b_k \, \partial_k w , \qquad b_k = - \sum_{i,j} \partial_{ij} v \int_0^1 \partial_{p_k} a_{ij} \big( \nabla v + s \nabla w \big) \, ds . $$ {#eq:eql-linearized}
By assumption $Lw \le 0$ in $U$. Let $V \Subset U$. On the compact set $\bar V$ the gradients and the second derivatives of $u$ and $v$ are bounded. So $L$ is uniformly elliptic in $V$ with bounded coefficients, and it has no term of order zero.

*Part 1.* Suppose that $m = \max_{\bar U} w > 0$. The set $E = \{ x \in \bar U : w(x) = m \}$ is compact, and it lies in $U$, since $w \le 0$ on $\partial U$. Choose an open set $V$ with $E \subset V \Subset U$. On $\partial V$ we have $w < m$. But @thm:emx-weak says $\max_{\bar V} w = \max_{\partial V} w < m$. This is a contradiction.

*Part 2.* Here $w \le 0$, and $E = \{ x \in U : w(x) = 0 \}$ is closed in $U$ and not empty. Let $x \in E$ and let $V \Subset U$ be a ball with center $x$. By @thm:emx-strong $w = 0$ in $V$. So $E$ is open, and $E = U$.
:::

@fig:eql-comparison shows both parts. The operator $L$ depends on $u$ and $v$, and near $\partial U$ its coefficients may be unbounded. The proof avoids this with the set $V$ around the points of the maximum.

::: figure fig:eql-comparison {fig=n11-eql-comparison width=0.95}
Two films with the same outer ring, in profile. (a) Two solutions that are ordered on the boundary stay ordered. (b) The impossible case: $u$ touches $v$ from below at an inner point. At this point $\nabla u = \nabla v$, and $w = u - v$ solves a linear equation and has a maximum there.
:::

::: corollary cor:eql-unique (Uniqueness and the size of a solution)
For each $g \in C(\partial U)$ there is at most one $u \in C^2(U) \cap C(\bar U)$ with $Qu = 0$ in $U$ and $u = g$ on $\partial U$. It satisfies $\min g \le u \le \max g$. If $u$ and $v$ solve $Q u = Q v = 0$ and are continuous on $\bar U$, then $\max_{\bar U} |u - v| = \max_{\partial U} |u - v|$.
:::

::: proof
Let $m = \max_{\partial U} |u - v|$. The function $v + m$ is a solution, and $u \le v + m$ on $\partial U$. By @thm:eql-comparison $u \le v + m$ in $U$, and in the same way $v \le u + m$. For equal boundary values $m = 0$. The bounds for $u$ come from comparison with the constants $\min g$ and $\max g$.
:::

So step 1 of the plan is done, and with no condition on $U$.

::: example ex:eql-two-films (A wire moved by one millimeter)
Two wires over the same curve $\partial U$ differ in height by at most $1$ mm. Then the two films differ in height by at most $1$ mm, at each point and for every shape of the wires. The gradients can differ more. Near a boundary point nothing in @cor:eql-unique bounds them.
:::

The form of the equation matters for the proof. If the equation contains $u$ itself with the wrong sign, then two solutions with the same boundary values are possible, as for linear equations with $c < 0$. @exr:eql-no-comparison has an example that one can write down.

::: check chk:eql-comparison
1. Let $u$ solve the minimal surface equation in $U$. Which multiples $tu$ solve it too?
2. What is $L$ in @eq:eql-linearized if $Q = -\Delta$?
3. Why do we need $V$ in the proof of part 1? Which of the coefficients can be unbounded in $U$?
4. Let $u$ and $v$ be two solutions in a connected $U$ with $u \le v$ and $u \ne v$. Can they be equal at a point of $U$?
:::
