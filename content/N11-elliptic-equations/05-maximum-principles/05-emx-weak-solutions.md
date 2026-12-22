---
title: Weak solutions
---

## A test function in place of a maximum

A function in $H^1(U)$ has no value at a point, and no second derivatives. The argument with the matrix $D^2 u$ is lost. The largest value is now the *essential supremum*: $\operatorname{ess\,sup}_U u$ is the smallest $M \le \infty$ with $u \le M$ almost everywhere. In place of a point where $u$ is large we use the set where $u > k$, and the test function $(u - k)_+$ that lives on it (@fig:emx-truncation).

Let $L$ be in divergence form as in @def:ewk-elliptic, with the bilinear form $a(u, v)$ of @eq:ewk-form. We say that $u \in H^1(U)$ satisfies $Lu \le \ell$ *in the weak sense* if
$$ a(u, v) \le \ell(v) \qquad \text{for all } v \in H_0^1(U) \text{ with } v \ge 0 . $$ {#eq:emx-weak-sub}
For the boundary values we use the definition of @sec:esb-energy-space: $u \le k$ on $\partial U$ means $(u - k)_+ \in H_0^1(U)$. Here $u$ is a *weak subsolution*, and $Lu \ge \ell$ defines a *weak supersolution*.

::: figure fig:emx-truncation {fig=n11-emx-truncation width=0.95}
(a) A function $u$ and a level $k$. The function $v = (u - k)_+$ is not $0$ where $u$ is above the level, and the shaded area is its integral. (b) The square of $\nabla v$. It is $0$ outside the set $\{ u > k \}$, and also on the flat top of $u$. When $k$ comes close to $\sup u$, the set $\{ \nabla v \ne 0 \}$ becomes small.
:::

With $c \ge 0$ and $b = 0$ the test with $v = (u - k)_+$ is a proof in one line: $a_0 \lVert \nabla v \rVert^2 \le a(u, v) \le 0$. A drift term adds an integral on the right side, and this integral has no sign. It has one good property. It lives only where $\nabla v \ne 0$, and this set is small when $k$ is near the supremum.

::: theorem thm:emx-weak-solutions (Weak maximum principle in the energy space)
Let $U$ be bounded, and let $L$ be uniformly elliptic in divergence form with bounded measurable coefficients and $c \ge 0$. Let $u \in H^1(U)$ satisfy $Lu \le 0$ in the weak sense, and let $k_0 \ge 0$ with $u \le k_0$ on $\partial U$. Then $u \le k_0$ almost everywhere in $U$.
:::

::: proof
*The plan.* We suppose that $u$ is larger than $k_0$ on a set of positive measure. For levels $k$ below the supremum of $u$ we test with $v_k = (u - k)_+$. The equation bounds $\nabla v_k$ by $v_k$. The inequality of Sobolev bounds $v_k$ by $\nabla v_k$, with a factor that is small if the set $\{ \nabla v_k \ne 0 \}$ is small. So this set cannot be small for any $k$. But it shrinks to nothing when $k$ goes to the supremum.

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

This keeps two promises. Chapter 3 needed $b = 0$, or a large additional term $\mu u$, for uniqueness. Now each bounded drift is allowed. In @cor:edq-classical the condition of uniqueness is satisfied for every $c \ge 0$. The method is new for us: *uniqueness gives existence*, and uniqueness came from the maximum principle, not from an energy that is positive. For large $b$ the form $a(u, u)$ takes negative values.

::: example ex:emx-outward (A drift that keeps the cold out)
On $U = (-1, 1)$ let $b(x) = \beta$ for $x > 0$ and $b(x) = -\beta$ for $x < 0$, with $\beta > 0$. This drift jumps, so no solution of $-u'' + b u' = 1$ is of class $C^2$. The weak solution in $H_0^1(U)$ exists by @cor:emx-solvability. It is even. For $x > 0$ we need $u'' = \beta u' - 1$ and $u'(0) = 0$, so
$$ u'(x) = -\frac{e^{\beta x} - 1}{\beta} , \qquad u(0) = \int_0^1 \frac{e^{\beta x} - 1}{\beta} \, dx = \frac{e^\beta - 1 - \beta}{\beta^2} . $$
For $\beta \to 0$ this tends to $\frac12$. For $\beta = 10$ it is $220.2$. So the exponential in the constant of @prop:emx-bound is necessary.
:::

## Eigenfunctions are bounded

The method of levels does more than compare with $0$. It gives a bound where the boundary values and the right side do not. We need it once, in @sec:emx-iteration.

::: lemma lem:emx-bounded (Eigenfunctions are bounded)
Let $U$ be bounded, and let $\varphi \in H_0^1(U)$ be a weak solution of $-\Delta \varphi = \lambda \varphi$ with $\lambda > 0$. Then $\varphi$ is bounded.
:::

::: proof
It is enough to bound $\varphi$ from above. For $t > 0$ let $v = (\varphi - t)_+ \in H_0^1(U)$, $m(t) = |\{ \varphi > t \}|$ and $h(t) = \int_U v \, dx$. Test the equation with $v$. On $\{ \varphi > t \}$ we have $\varphi = v + t$, so
$$ \lVert \nabla v \rVert^2 = \lambda \int_U \varphi v \, dx = \lambda \lVert v \rVert^2 + \lambda t \, h(t) . $$
By @eq:emx-volume, for $n \ge 1$, $\lVert v \rVert \le C_n m(t)^{1/n} \lVert \nabla v \rVert$. Since $m(t) \to 0$ for $t \to \infty$, there is a $t_0 > 0$ with $\lambda C_n^2 m(t)^{2/n} \le \frac12$ for $t \ge t_0$. For these $t$ we get $\lVert \nabla v \rVert^2 \le 2 \lambda t \, h(t)$. Hölder's inequality gives
$$ h(t)^2 \le m(t) \, \lVert v \rVert^2 \le C_n^2 \, m(t)^{1 + 2/n} \, 2 \lambda t \, h(t) , \qquad \text{so} \quad h(t) \le C t \, m(t)^s , \quad s = 1 + \tfrac2n , $$
with $C = 2 \lambda C_n^2$. By Fubini's theorem $h(t) = \int_t^\infty m(\tau) \, d\tau$. So $h$ is locally Lipschitz with $h' = -m$ almost everywhere. Suppose that $h(t) > 0$ for all $t$. Then for almost all $t \ge t_0$
$$ \frac{d}{dt} \, h^{1 - 1/s} = -\Big( 1 - \frac1s \Big) h^{-1/s} \, m \le -\Big( 1 - \frac1s \Big) (C t)^{-1/s} . $$
Since $\frac1s < 1$, the integral of the right side over $(t_0, \infty)$ is $-\infty$. But $h^{1 - 1/s} \ge 0$. This is a contradiction. So $h(t) = 0$ for some $t$, and $\varphi \le t$ almost everywhere.
:::

::: check chk:emx-weak-solutions
1. Let $u \in H^1(U)$ be continuous on $\bar U$ with $u \le 0$ on $\partial U$ at each point. Is $u \le 0$ on $\partial U$ in our sense?
2. Where does the proof of @thm:emx-weak-solutions use $k \ge 0$?
3. The adjoint operator is $L^* v = -\operatorname{div}(A^T \nabla v + b v) + cv$. Let $c = 0$. Has $L^* v = \ell$ exactly one weak solution in $H_0^1(U)$ for each $\ell$?
4. In @ex:emx-outward change the sign of $\beta$. What is $u(0)$ for large $|\beta|$?
:::
