---
title: Limited memory
---

For $n$ from $10^4$ to $10^8$, the dense matrix $H_k$ of BFGS does not fit in memory, or its $O(n^2)$ work per step is too much. The limited-memory method keeps a few vectors instead.

::: definition def:qnwt-lbfgs (L-BFGS)
Let $m \ge 1$ be the memory. **L-BFGS** keeps the last $m$ pairs $(s_i, y_i)$, $i = k-m, \dots, k-1$, and takes the step $p_k = -H_k \nabla f(x_k)$, where $H_k$ is the result of the BFGS updates @eq:qnwt-bfgs-h of $H_k^0 = \gamma_k I$ by these pairs, oldest first, with
$$ \gamma_k = \frac{s_{k-1}^{\mathsf T} y_{k-1}}{y_{k-1}^{\mathsf T} y_{k-1}} . $$ {#eq:qnwt-gamma}
The matrix $H_k$ is never formed.
:::

::: lean def:qnwt-lbfgs
:::

The method is due to Nocedal [@nocedal1980]. The number $\gamma_k$ estimates the inverse curvature along the last step [@nocedal2006, eq. (7.20)]. Each $H_k$ starts again from $\gamma_k I$, so the information of the pairs older than $m$ steps is lost.

## The two-loop recursion

::: proposition prop:qnwt-two-loop (Two-loop recursion) {lean="none: the proof that the two loops give the product needs a long induction on the stored pairs"}
Let $(s_i, y_i)$, $i = 1, \dots, m$, be pairs with $s_i^{\mathsf T} y_i > 0$, oldest first, let $\sigma_i = 1/(y_i^{\mathsf T} s_i)$, and let $H$ be the result of the updates @eq:qnwt-bfgs-h of $\gamma I$ by the pairs in this order. For $g \in \mathbb{R}^n$ set $q_m = g$ and, for $i = m, \dots, 1$,
$$ a_i = \sigma_i s_i^{\mathsf T} q_i , \qquad q_{i-1} = q_i - a_i y_i . $$
Then set $r_0 = \gamma q_0$ and, for $i = 1, \dots, m$, $r_i = r_{i-1} + (a_i - \sigma_i y_i^{\mathsf T} r_{i-1}) s_i$. Then $r_m = H g$. With the numbers $\sigma_i$ stored, the recursion takes $4mn + n + 2m$ multiplications.
:::

The plan of the proof follows. Write $V_i = I - \sigma_i y_i s_i^{\mathsf T}$, so that the update by the pair $i$ is $H \mapsto V_i^{\mathsf T} H V_i + \sigma_i s_i s_i^{\mathsf T}$. Unroll the $m$ updates:
$$ H = V_m^{\mathsf T} \cdots V_1^{\mathsf T} (\gamma I) V_1 \cdots V_m + \sum_{i=1}^m \sigma_i V_m^{\mathsf T} \cdots V_{i+1}^{\mathsf T} s_i s_i^{\mathsf T} V_{i+1} \cdots V_m . $$
Since $V_i q = q - (\sigma_i s_i^{\mathsf T} q) y_i$, the first loop computes $q_{i-1} = V_i \cdots V_m g$, and $a_i$ is the factor $\sigma_i s_i^{\mathsf T} V_{i+1} \cdots V_m g$ of the term $i$. Since $V_i^{\mathsf T} r = r - (\sigma_i y_i^{\mathsf T} r) s_i$, the second loop forms $r_i = V_i^{\mathsf T} r_{i-1} + a_i s_i$. It applies the factors from the inside out and adds each term when it is reached. Each loop step takes $2n + 1$ multiplications and the scaling $n$. @exr:qnwt-two-loop-proof asks for the details. `TestTwoLoop` compares the recursion with three explicit updates of $\gamma I$ in $\mathbb{R}^3$ and finds agreement to $10^{-12}$.

::: algorithm alg:qnwt-lbfgs (L-BFGS) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, a start $x_0$, the memory $m$ and a tolerance $\varepsilon$.
1. set $x = x_0$ and $g = \nabla f(x)$, with no stored pairs
2. while $\lVert g \rVert \ge \varepsilon$:
3. | compute $r = H g$ by @prop:qnwt-two-loop with $\gamma$ of @eq:qnwt-gamma ($\gamma = 1$ with no pairs), and set $p = -r$
4. | find $t$ by @alg:qnwt-wolfe-search with $c_1 = 10^{-4}$ and $c_2 = 0.9$
5. | set $s = tp$, $x = x + s$, $y = \nabla f(x) - g$ and $g = \nabla f(x)$
6. | store $(s, y)$; if more than $m$ pairs are stored, drop the oldest
7. return $x$
:::

The function `TwoLoop` does line 3. It computes $y_i^{\mathsf T} s_i$ again in each loop instead of storing $\sigma_i$:

```go file=examples/C4/newton/newton.go region=two-loop
q := append([]float64(nil), g...)
m := len(S)
a := make([]float64, m)
for i := m - 1; i >= 0; i-- { // newest pair first
    a[i] = convex.Dot(S[i], q) / convex.Dot(Y[i], S[i])
    q = axpy(q, -a[i], Y[i])
}
gamma := 1.0
if m > 0 {
    gamma = convex.Dot(S[m-1], Y[m-1]) / convex.Dot(Y[m-1], Y[m-1])
}
r := axpy(make([]float64, len(q)), gamma, q) // r = H_0 q
// oldest pair first
for i := 0; i < m; i++ {
    b := convex.Dot(Y[i], r) / convex.Dot(Y[i], S[i])
    r = axpy(r, a[i]-b, S[i])
}
return r
```

By the Wolfe conditions each new pair has $s^{\mathsf T} y > 0$, so by @prop:qnwt-bfgs-positive every $H_k$ is positive definite and every $p_k$ is a [[descent-direction|descent direction]].

## A large problem

Take ridge regularized logistic regression
$$ f(w) = \frac{1}{N} \sum_{i=1}^N \log \big( 1 + e^{-b_i a_i^{\mathsf T} w} \big) + \frac{\lambda}{2} \lVert w \rVert^2 $$
with $N = 2000$ samples $a_i \in \mathbb{R}^n$, $n = 10\,000$ features, $20$ nonzero entries per sample, labels $b_i = \pm 1$ and $\lambda = 10^{-3}$. From $w = 0$ to $\lVert \nabla f \rVert < 10^{-6}$, L-BFGS with the memory $m = 3$, $10$ and $30$ needs $74$, $59$ and $49$ steps, with $151$, $124$ and $103$ values of $f$ and $\nabla f$. All three reach $f = 0.3039082522$. Gradient descent with backtracking needs $6988$ steps (`TestLBFGSLogistic`).

L-BFGS with $m = 30$ stores $2mn = 600\,000$ numbers, against $10^8$ for the dense $H$ of BFGS. A larger memory saves steps, but each step costs more. The usual choice is $m$ from $3$ to $20$ [@nocedal2006, Section 7.2].

L-BFGS is the default method for smooth problems of medium and large size. It needs only $f$ and $\nabla f$, it costs $O(mn)$ per step, and it adapts its step by the line search. Nesterov's method (@alg:nest-agd) needs the constant $L$ and has no line search. For L-BFGS only linear convergence is proved [@liu1989], but in practice it is often much faster (@fig:qnwt-rates). It can fail on nonsmooth $f$ and on badly conditioned problems.

::: figure fig:qnwt-rates {fig=c4-qnwt-rates width=0.8}
The norm $\lVert \nabla f(x_k) \rVert$ against $k$ on Rosenbrock's function from $(-1.2, 1)$, on a logarithmic scale. Damped Newton reaches $10^{-8}$ in $21$ steps, BFGS in $33$ and L-BFGS with $m = 5$ in $36$. Gradient descent stays above $10^{-2}$ until step $2435$.
:::

::: check chk:qnwt-lbfgs
Run @prop:qnwt-two-loop with $m = 1$, $s_1 = (1, 0)$, $y_1 = (2, 1)$ and $g = (1, 1)$. Check that $r_1 = H g$, where $H$ is @eq:qnwt-bfgs-h applied to $\gamma I$ with $\gamma$ of @eq:qnwt-gamma.
:::
