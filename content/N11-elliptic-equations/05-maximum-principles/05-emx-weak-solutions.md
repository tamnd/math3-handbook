---
title: Weak solutions
---

## A test function in place of a maximum

A function in $H^1(U)$ has no value at a point, and no second derivatives. The largest value is now the *essential supremum*: $\operatorname{ess\,sup}_U u$ is the smallest $M \le \infty$ with $u \le M$ almost everywhere. In place of a point where $u$ is large we use the set where $u > k$, and the test function $(u - k)_+$ that lives on it (@fig:emx-truncation).

Let $L$ be in divergence form as in @def:ewk-elliptic, with the bilinear form $a(u, v)$ of @eq:ewk-form. We say that $u \in H^1(U)$ satisfies $Lu \le \ell$ *in the weak sense* if $a(u, v) \le \ell(v)$ for all $v \in H_0^1(U)$ with $v \ge 0$.

For the boundary values we use the definition of @sec:esb-energy-space: $u \le k$ on $\partial U$ means $(u - k)_+ \in H_0^1(U)$. Here $u$ is a *weak subsolution*, and $Lu \ge \ell$ defines a *weak supersolution*.

::: figure fig:emx-truncation {fig=n11-emx-truncation width=0.95}
(a) A function $u$ and a level $k$. The shaded area is the integral of $v = (u - k)_+$. (b) The square of $\nabla v$. It is $0$ outside the set $\{ u > k \}$, and also on the flat top of $u$. When $k$ comes close to $\sup u$, the set $\{ \nabla v \ne 0 \}$ becomes small.
:::

With $c \ge 0$ and $b = 0$ the test with $v = (u - k)_+$ is a proof in one line: $a_0 \lVert \nabla v \rVert^2 \le a(u, v) \le 0$. A drift term adds an integral that has no sign. Then the equation bounds $\nabla v$ by $v$, and Sobolev's inequality bounds $v$ by $\nabla v$, with a small factor if the set $\{ \nabla v \ne 0 \}$ is small. So this set cannot be small. But it shrinks to nothing when $k$ goes to the supremum.

::: theorem thm:emx-weak-solutions (Weak maximum principle in the energy space)
Let $U$ be bounded, and let $L$ be uniformly elliptic in divergence form with bounded measurable coefficients and $c \ge 0$. Let $u \in H^1(U)$ satisfy $Lu \le 0$ in the weak sense, and let $k_0 \ge 0$ with $u \le k_0$ on $\partial U$. Then $u \le k_0$ almost everywhere in $U$.
:::

::: proof
*Step 1: the test.* Let $M = \operatorname{ess\,sup}_U u$, and suppose that $k_0 < M \le \infty$. For $k_0 \le k < M$ the function $v_k = \big( (u - k_0)_+ - (k - k_0) \big)_+$ is in $H_0^1(U)$ by @prop:esb-zero-rules, and $v_k \ne 0$. By @lem:esb-truncation $\nabla v_k = \nabla u$ almost everywhere on $\{ u > k \}$, and $\nabla v_k = 0$ almost everywhere on the rest. Since $k \ge 0$, we have $c u v_k \ge 0$. So $a(u, v_k) \le 0$ gives
$$ a_0 \lVert \nabla v_k \rVert^2 \le \int_U A \nabla v_k \cdot \nabla v_k \, dx \le -\int_U (b \cdot \nabla v_k) \, v_k \, dx \le \lVert b \rVert_\infty \, \lVert \nabla v_k \rVert \, \lVert v_k \rVert . $$ {#eq:emx-energy-step}
We have $\nabla v_k \ne 0$, because $v_k \ne 0$ is in $H_0^1(U)$. Hence $\lVert \nabla v_k \rVert \le \beta \lVert v_k \rVert$ with $\beta = \lVert b \rVert_\infty / a_0$.

*Step 2: a set that is not small.* Let $E_k = \{ \nabla v_k \ne 0 \}$. For $n \ge 2$ the inequalities @eq:emx-volume-step hold for $v_k$ with the set $E_k$ in place of $E$, because they use only that the gradient is $0$ outside the set. For $n = 1$ we have $|v_k| \le \int_{E_k} |v_k'| \, dx \le |E_k|^{1/2} \lVert v_k' \rVert$. So
$$ \lVert v_k \rVert \le C_n |E_k|^{1/n} \lVert \nabla v_k \rVert \ \ (n \ge 2) , \qquad \lVert v_k \rVert \le |U|^{1/2} |E_k|^{1/2} \lVert v_k' \rVert \ \ (n = 1) . $$ {#eq:emx-gradient-set}
Together with step 1 this gives $1 \le \beta C_n |E_k|^{1/n}$, or $1 \le \beta |U|^{1/2} |E_k|^{1/2}$ for $n = 1$. In each case $|E_k| \ge \delta$ with a number $\delta > 0$ that does not depend on $k$. For $b = 0$ this is already a contradiction.

*Step 3: the level goes to the supremum.* Let $k_j$ increase to $M$. Up to null sets $E_{k_j} \subset \{ k_j < u < M \}$: if $M < \infty$, then $\nabla u = 0$ almost everywhere on $\{ u = M \}$ by @lem:esb-truncation, and if $M = \infty$, then $u < M$ almost everywhere. The sets $\{ k_j < u < M \}$ decrease and have an empty intersection, and $|U| < \infty$. So their measures tend to $0$. This contradicts $|E_{k_j}| \ge \delta$. Hence $M \le k_0$.
:::

If $c = 0$, the number $k_0$ may be negative: use the theorem for $u - k_0$, which satisfies the same inequality. The condition on $b$ can be weakened, but not to $b \in L^2$ (see the notes).

## Uniqueness and existence

::: corollary cor:emx-solvability (The Dirichlet problem for c ≥ 0)
Let $U$ and $L$ be as in @thm:emx-weak-solutions.

1. If $u, v \in H^1(U)$ satisfy $Lu \le Lv$ in the weak sense, that is, $a(u - v, w) \le 0$ for all $w \ge 0$ in $H_0^1(U)$, and if $u \le v$ on $\partial U$, then $u \le v$ almost everywhere in $U$.
2. For each $\ell \in H^{-1}(U)$ there is exactly one weak solution $u \in H_0^1(U)$ of $Lu = \ell$, and $\lVert u \rVert_{H^1(U)} \le C \lVert \ell \rVert_{H^{-1}(U)}$. Here $C$ depends only on $U$ and on the coefficients of $L$.
:::

::: proof
*Part 1.* Use the theorem for $u - v$ and $k_0 = 0$.

*Part 2.* Let $u \in H_0^1(U)$ be a weak solution of $Lu = 0$. By part 1 for $u$ and $0$ in both orders, $u = 0$. So the space $N$ of @thm:ewk-fredholm is $\{ 0 \}$. Its parts 1 and 4 give the statement.
:::

Chapter 3 needed $b = 0$, or a large additional term $\mu u$. Now each bounded drift is allowed, and the condition of uniqueness in @cor:edq-classical holds for every $c \ge 0$. Here *uniqueness gives existence*, and uniqueness came from the maximum principle. The energy could not give it: for large $b$ the form $a(u, u)$ can take negative values.

::: example ex:emx-outward (A drift that keeps the cold out)
On $U = (-1, 1)$ let $b(x) = \beta$ for $x > 0$ and $b(x) = -\beta$ for $x < 0$, with $\beta > 0$. This drift jumps, so no solution of $-u'' + b u' = 1$ is of class $C^2$. The weak solution in $H_0^1(U)$ exists by @cor:emx-solvability. It is even. For $x > 0$ we need $u'' = \beta u' - 1$ and $u'(0) = 0$, so
$$ u'(x) = -\frac{e^{\beta x} - 1}{\beta} , \qquad u(0) = \int_0^1 \frac{e^{\beta x} - 1}{\beta} \, dx = \frac{e^\beta - 1 - \beta}{\beta^2} . $$
For $\beta \to 0$ this tends to $\frac12$. For $\beta = 10$ it is $220.2$. So the exponential in the constant of @prop:emx-bound is necessary.
:::

::: check chk:emx-weak-solutions
1. Let $u \in H^1(U)$ be continuous on $\bar U$ with $u \le 0$ on $\partial U$ at each point. Is $u \le 0$ on $\partial U$ in our sense?
2. Where does the proof of @thm:emx-weak-solutions use $k \ge 0$?
3. The adjoint operator is $L^* v = -\operatorname{div}(A^T \nabla v + b v) + cv$. Let $c = 0$. Has $L^* v = \ell$ exactly one weak solution in $H_0^1(U)$ for each $\ell$?
4. In @ex:emx-outward change the sign of $\beta$. What is $u(0)$ for large $|\beta|$?
:::
