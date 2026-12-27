---
title: Cut at T
---

A computer cannot work with an infinite interval. The natural idea is to cut the half-line at a large number $T$ and to solve
$$ u(x) - \int_0^T k(x - y) \, u(y) \, dy = g(x) , \qquad 0 < x < T . $$ {#eq:whop-cut}
Does this equation have a solution $u_T$, and does $u_T$ tend to the solution on the half-line as $T \to \infty$? This way to solve an equation is the **finite section method**. For Wiener-Hopf equations the answer depends on the winding number.

::: example ex:whop-cut (Cut equations for λ = 3/8)
Let $k(x) = \frac38 e^{-|x|}$ and $g = 1$. As in @sec:whop-opening the equation @eq:whop-cut is the differential equation $u'' = \frac14 u - 1$ with $u'(0) = u(0) - 1$, but now there is the second condition $u'(T) = 1 - u(T)$. The solution is
$$ u_T(x) = 4 - \frac{6}{3 + e^{-T/2}} \big( e^{-x/2} + e^{-(T - x)/2} \big) . $$
The solution on the half-line is $u(x) = 4 - 2e^{-x/2}$. We compare the two at the edge and in the middle.

| $T$ | $u_T(0)$ | $u(0)$ | $u_T(\frac T2)$ | $u(\frac T2)$ |
| --- | --- | --- | --- | --- |
| 2 | 1.5631 | 2 | 1.8389 | 2.7869 |
| 4 | 1.8273 | 2 | 2.5920 | 3.2642 |
| 8 | 1.9757 | 2 | 3.4619 | 3.7293 |

On each fixed interval $[0, a]$ we have $u_T \to u$. But at the far end $u_T(T) = u_T(0) \to 2$, while $u(T) \to 4$. The cut makes a second edge, and $u_T$ feels it over a length of about 2. For the particle of @sec:whop-opening there are now two edges where it can be lost.
:::

::: algorithm alg:whop-cut (The cut equation by the midpoint rule)
Input: the kernel $k$, the right side $g$, the length $T$ and a number $n$. Output: approximate values $u_i$ of $u_T$ at the midpoints $(i + \frac12) h$ with $h = \frac Tn$. Replace the integral by the midpoint rule, and solve the linear system.

```go file=examples/N24/wienerhopf/wienerhopf.go region=cut
h := T / float64(n)
a, b := make([][]float64, n), make([]float64, n)
for i := range a {
    a[i] = make([]float64, n)
    for j := range a[i] {
        a[i][j] = -h * k(float64(i-j)*h)
    }
    a[i][i]++
    b[i] = g((float64(i) + 0.5) * h)
}
return Solution{k, g, h, layers.Solve(a, b)}
```

The matrix has the same number on each diagonal, so it is a Toeplitz matrix as in Chapter 10. At other points the equation itself gives $u_T(x) \approx g(x) + h \sum_j k(x - x_j) u_j$. For @ex:whop-cut with $T = 4$ the program finds these values of $u_T(0)$; the exact value is 1.827342.

| $n$ | 50 | 100 | 200 | 400 |
| --- | --- | --- | --- | --- |
| $u_T(0)$ | 1.828128 | 1.827538 | 1.827391 | 1.827354 |
:::

## Two triangular factors

For $T > 0$ let $P_T$ be the operator that multiplies a function on $(0, \infty)$ by the indicator function of $(0, T)$. We write $L^p(0, T)$ for the subspace of the functions in $L^p(0, \infty)$ that are 0 on $(T, \infty)$. The operator of @eq:whop-cut is
$$ A_T = P_T W_\sigma P_T \quad \text{on } L^p(0, T) . $$ {#eq:whop-section}

For $p < \infty$ we have $P_T g \to g$ in $L^p(0, \infty)$ as $T \to \infty$. For $p = \infty$ this is false, for example for $g = 1$. So let $X_p = L^p(0, \infty)$ for $p < \infty$, and let $X_\infty$ be the space of all $g \in L^\infty(0, \infty)$ with $\lVert g - P_T g \rVert_\infty \to 0$. This is a closed subspace of $L^\infty(0, \infty)$. For $\tau \in \mathcal{W}$ the operator $W_\tau$ maps $X_\infty$ into itself. To see this, it is enough to take $g$ with $g = P_S g$ for some $S$. Then $\int_0^S f(x - y) g(y) \, dy$ is at most $\lVert g \rVert_\infty \int_{x - S}^\infty |f| \, dt$, and this tends to 0.

Let $\kappa = 0$ and $\sigma = \sigma_- \sigma_+$. The operators of the two factors are triangular. The value $W_{\sigma_+} u(x)$ depends only on $u$ in $(0, x)$, and $W_{\sigma_-} u(x)$ depends only on $u$ in $(x, \infty)$. So
$$ P_T W_{\sigma_+} = P_T W_{\sigma_+} P_T , \qquad W_{\sigma_-} P_T = P_T W_{\sigma_-} P_T , $$ {#eq:whop-triangular}
and the same holds for $\frac{1}{\sigma_+}$ and $\frac{1}{\sigma_-}$. In $W_\sigma = W_{\sigma_-} W_{\sigma_+}$ the order is wrong for the cut: $P_T W_{\sigma_-} W_{\sigma_+} P_T$ is not the product of the two cut operators. In the other order it is. So we compare $W_\sigma$ with $W_{\sigma_+} W_{\sigma_-}$.

::: lemma lem:whop-hankel (The wrong order costs a compact operator) {lean="none: rests on eq:whop-general-operator"}
Let $1 \le p \le \infty$. The operator $K = W_\sigma - W_{\sigma_+} W_{\sigma_-}$ is compact on $L^p(0, \infty)$, and it maps $L^p(0, \infty)$ into $X_p$.
:::

::: proof
Let $\sigma_+ = 1 + \hat f_+$ and $\sigma_- = 1 + \hat f_-$. By @eq:whop-defect, with $\sigma_+$ and $\sigma_-$ in this order, $K = R C_{\sigma_+} Q C_{\sigma_-} E$. For $u \in L^p(0, \infty)$ and $s > 0$ let $w(s)$ be the value of $C_{\sigma_-} E u$ at $-s$. Then
$$ w(s) = \int_0^\infty f_-(-s - y) \, u(y) \, dy , \qquad K u(x) = \int_0^\infty f_+(x + s) \, w(s) \, ds . $$ {#eq:whop-hankel}
So $K$ is the product of two operators of the form $H_f w(x) = \int_0^\infty f(x + s) w(s) \, ds$ with $f \in L^1(0, \infty)$. By Young's inequality $\lVert H_f w \rVert_p \le \lVert f \rVert_1 \lVert w \rVert_p$. For $f(x) = e^{-nx}$ we have $H_f w(x) = e^{-nx} \int_0^\infty e^{-ns} w(s) \, ds$. This operator has the rank 1, and its range is in $X_p$. By @lem:whop-approximation each $f$ is a limit in $L^1$ of finite sums of such functions. So $H_f$ is a limit of finite rank operators, and it is compact (@prop:fred-ideal). Its range is in $X_p$, because $X_p$ is closed.
:::

## Convergence

::: theorem thm:whop-finite-section (The finite section method) {lean="none: rests on thm:whop-krein"}
Let $\sigma = 1 - \hat k$ with $k \in L^1(\mathbb{R})$ have no zero on $\mathbb{R}$ and the winding number 0, and let $1 \le p \le \infty$.

1. There are $T_0$ and $M$ such that for all $T \ge T_0$ and each $g \in L^p(0, T)$ the equation @eq:whop-cut has exactly one solution $u_T \in L^p(0, T)$, and $\lVert u_T \rVert_p \le M \lVert g \rVert_p$.
2. Let $p < \infty$, let $g \in L^p(0, \infty)$, and let $u \in L^p(0, \infty)$ be the solution of $W_\sigma u = g$. Let $u_T$ be the solution of @eq:whop-cut, with $u_T = 0$ on $(T, \infty)$. Then $\lVert u_T - u \rVert_p \to 0$ as $T \to \infty$. The same is true for $p = \infty$ and $g \in X_\infty$.
3. Let $p = \infty$ and $g \in L^\infty(0, \infty)$. Then $u_T \to u$ uniformly on $(0, a)$ for each $a$.
:::

::: proof
The plan: the cut operator of $B = W_{\sigma_+} W_{\sigma_-}$ is a product of two triangular operators, and we can write down its inverse. The rest is $P_T K P_T$ with a compact $K$. A compact operator turns pointwise convergence of operators into convergence in norm, so the inverse of $A_T$ exists near the inverse of $W_\sigma$.

*Step 1: the cut operator of $B$.* Let $B_T = P_T B P_T$ on $L^p(0, T)$. By @eq:whop-triangular $B_T$ is the product of $P_T W_{\sigma_+} P_T$ and $P_T W_{\sigma_-} P_T$. Also by @eq:whop-triangular
$$ (P_T W_{\sigma_+} P_T)(P_T W_{1/\sigma_+} P_T) = P_T W_{\sigma_+} W_{1/\sigma_+} P_T = P_T , $$
and in the same way for the other order and for $\sigma_-$. So $B_T$ is invertible. The operator $D_T = B_T^{-1} P_T$ on $L^p(0, \infty)$ is
$$ D_T = P_T W_{1/\sigma_-} P_T W_{1/\sigma_+} P_T , \qquad \lVert D_T \rVert \le N = \Big\lVert \frac{1}{\sigma_-} \Big\rVert \, \Big\lVert \frac{1}{\sigma_+} \Big\rVert . $$

*Step 2: strong convergence.* Let $D = W_{1/\sigma_-} W_{1/\sigma_+}$, the inverse of $B$. We claim that $D_T g \to D g$ in $L^p$ for each $g \in X_p$. Put $v = W_{1/\sigma_+} g$. By @eq:whop-triangular $P_T W_{1/\sigma_+} P_T g = P_T v$. So
$$ D_T g - D g = P_T W_{1/\sigma_-} (P_T v - v) + (P_T - I) D g . $$
Both terms tend to 0, because $v$ and $Dg$ are in $X_p$.

*Step 3: convergence in norm.* Let $C_T = I + D_T K$ and $C = I + DK$ on $L^p(0, \infty)$. The set $\{K w : \lVert w \rVert_p \le 1\}$ has a compact closure in $X_p$ by @lem:whop-hankel. The operators $D_T$ are bounded by $N$ and converge at each point of $X_p$, so they converge uniformly on this compact set. Hence $\lVert C_T - C \rVert = \lVert (D_T - D) K \rVert \to 0$. We have $C = D(B + K) = D W_\sigma$. This operator is invertible by @thm:whop-krein, since $\kappa = 0$. So there is a $T_0$ such that $C_T$ is invertible for $T \ge T_0$ with $\lVert C_T^{-1} \rVert \le 2 \lVert C^{-1} \rVert$, and $C_T^{-1} \to C^{-1}$ in norm.

*Step 4: the cut equation.* Let $T \ge T_0$ and $g \in L^p(0, \infty)$. We have $A_T = B_T + P_T K P_T$. Let $u \in L^p(0, T)$. We multiply $A_T u = P_T g$ by $B_T^{-1}$ and get the equivalent equation $u + D_T K u = D_T g$, that is, $C_T u = D_T g$. So
$$ u_T = C_T^{-1} D_T g $$ {#eq:whop-section-solution}
is the only possible solution. It is a solution, since $u_T = D_T g - D_T K u_T$ is in $L^p(0, T)$. The bound in part 1 holds with $M = 2N \lVert C^{-1} \rVert$. If $g \in X_p$, then $u_T \to C^{-1} D g$ by Steps 2 and 3. From $C = D W_\sigma$ we get $C^{-1} D g = W_\sigma^{-1} g = u$. This is part 2.

*Step 5: bounded $g$.* Let $p = \infty$ and $g \in L^\infty(0, \infty)$. We say that $w_T \to w$ *locally* if the norms $\lVert w_T \rVert_\infty$ are bounded and $w_T \to w$ uniformly on each $(0, a)$. Let $w_T \to w$ locally. Then two facts hold.

- For $\tau \in \mathcal{W}$ also $W_\tau w_T \to W_\tau w$ locally. For $x < a$ and $b > a$ the part of the integral with $y < b$ tends to 0 uniformly in $x$, and the part with $y > b$ is at most $C \int_{-\infty}^{a - b} |f| \, dt$. This is small for large $b$.
- $\lVert K(w_T - w) \rVert_\infty \to 0$. The operator $K$ is a product of two operators of the form $H_f$, and both are bounded on $L^\infty$. So it is enough to show this for the operator that acts first. For $H_f$ the integral $\int_0^\infty |f(x + s)| \, |w_T(s) - w(s)| \, ds$ is at most $\lVert f \rVert_1 \sup_{s < b} |w_T(s) - w(s)|$ plus $C \int_b^\infty |f| \, dt$ for each $x$.

Since $P_T w_T \to w$ locally too, the first fact gives $D_T g \to D g$ locally. Let $b_T = D_T g$ and $b_\infty = D g$. Then $u = C^{-1} b_\infty$ and
$$ u_T - u = (C_T^{-1} - C^{-1}) b_\infty + C_T^{-1} (b_T - b_\infty) , \qquad C_T^{-1} (b_T - b_\infty) = (b_T - b_\infty) - C_T^{-1} D_T K (b_T - b_\infty) . $$
The first term tends to 0 in $L^\infty$ by Step 3. The last term does so by the second fact. The function $b_T - b_\infty$ tends to 0 locally. So $u_T \to u$ locally.
:::

The left side of @fig:whop-cut shows the convergence for our first kernel. The right side shows a symbol with $\kappa = -1$, which the theorem does not allow.

::: figure fig:whop-cut {fig=n24-whop-cut width=0.95}
Solutions of cut equations for $T = 2, 4, 8$ (thin lines). Left: the kernel $\frac38 e^{-|x|}$ with $g = 1$ and $\kappa = 0$. The solutions tend to $4 - 2e^{-x/2}$ (thick line) on each fixed interval. Right: the symbol $\frac{\omega + i}{\omega - i}$ with $g = e^{-x}$ and $\kappa = -1$. The solutions grow with $T$ and have no limit.
:::

## Other winding numbers

For $\kappa \ne 0$ the cut equation can have a unique solution for each $T$, and nothing in the numerical work gives a warning. But the solutions do not converge.

::: example ex:whop-cut-wrong (Cut equations with κ = 1 and κ = -1)
Take the two symbols of @ex:whop-mobius and $g = e^{-x}$. Both cut equations are Volterra equations, so they have exactly one solution for each $T$.

For $\sigma = \frac{\omega - i}{\omega + i}$ the solution is $u_T(x) = e^x$. The equation on the half-line has no solution in any $L^p(0, \infty)$. For $\sigma = \frac{\omega + i}{\omega - i}$ the cut equation is
$$ u(x) - 2 \int_x^T e^{x - y} \, u(y) \, dy = e^{-x} , $$
and its solution is $u_T(x) = \big( 1 + 2(T - x) \big) e^{-x}$. The equation on the half-line has the solutions $(1 - 2x)e^{-x} + c \, e^{-x}$. The cut equation takes the one with $c = 2T$.

| $T$ | $\kappa = 1$: $u_T(T)$ | $\kappa = -1$: $u_T(0)$ |
| --- | --- | --- |
| 2 | 7.3891 | 5 |
| 4 | 54.598 | 9 |
| 8 | 2980.96 | 17 |
:::

::: proposition prop:whop-cut-converse (Only the winding number 0) {lean="none: rests on thm:whop-krein"}
Let $\sigma = 1 - \hat k$ have no zero on $\mathbb{R}$, and let $1 \le p \le \infty$. Suppose that part 1 of @thm:whop-finite-section holds for some $T_0$ and $M$. Then $\kappa = 0$.
:::

::: proof
Suppose that $\kappa < 0$. By @thm:whop-krein there is a function $v \ne 0$ with $W_\sigma v = 0$, and $v = W_{1/\sigma_+} e^{-x}$ is in $X_p$. So $P_T v \to v$, and $A_T P_T v = P_T W_\sigma P_T v \to W_\sigma v = 0$. But $\lVert P_T v \rVert_p \le M \lVert A_T P_T v \rVert_p$ for $T \ge T_0$. In the limit $\lVert v \rVert_p \le 0$, a contradiction.

Suppose that $\kappa > 0$. Let $\tilde\sigma(\omega) = \sigma(-\omega)$, let $\tilde A_T = P_T W_{\tilde\sigma} P_T$, and let $q$ be the conjugate exponent. For $w \in L^q(0, T)$ the norm $\lVert w \rVert_q$ is the supremum of $\big| \int w h \, dx \big|$ over all $h \in L^p(0, T)$ with $\lVert h \rVert_p \le 1$. We write $h = A_T u$ with $\lVert u \rVert_p \le M$. By @eq:whop-transpose $\int w \, (A_T u) \, dx = \int (\tilde A_T w) \, u \, dx$, so $\lVert w \rVert_q \le M \lVert \tilde A_T w \rVert_q$. The winding number of $\tilde\sigma$ is $-\kappa < 0$, and the first case with $\tilde\sigma$ and $q$ gives a contradiction.
:::

So one must know $\kappa$ before one trusts a cut equation. If $\kappa \ne 0$, one can divide the symbol by $t^\kappa$ and work with the invertible factors of @eq:whop-three-factors. The theorem can also be read in the other direction. If a problem has a long interval $(0, T)$ and $\kappa = 0$, then near the edge 0 its solution is close to the solution on the half-line, and the factors give that one. Gohberg and Feldman wrote a book on this method for convolution equations [@gohbergfeldman1974].

::: check chk:whop-finite-section
1. In @ex:whop-cut, how large is $u(x) - u_T(x)$ at $x = 0$ for large $T$? Compare the rate with the zeros of $\sigma$.
2. Let $k = 0$ on $(-\infty, 0)$. How are $u_T$ and the solution $u$ on the half-line related? Is this true for each $\kappa \ge 0$?
3. Show that $P_T W_{\sigma_+} W_{\sigma_-} P_T$ is $(P_T W_{\sigma_+} P_T)(P_T W_{\sigma_-} P_T)$, and find a $\sigma$ for which $P_T W_{\sigma_-} W_{\sigma_+} P_T$ is not the product of the cut operators.
:::
