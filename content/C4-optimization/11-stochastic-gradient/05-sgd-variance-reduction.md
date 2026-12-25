---
title: Variance reduction
---

The noise of SGD does not vanish at the minimizer, since $\sigma^2(x^*) > 0$. This forces short steps and the slow rate $1/k$. Gradient descent has no noise and a linear rate, but each of its steps costs $n$ gradients. On a finite sum we can have both: a cheap step whose noise vanishes at $x^*$. Methods that do this are called methods of **variance reduction**.

## SVRG

Keep a snapshot $\tilde x$ with its full gradient $\nabla f(\tilde x)$, computed once. Near $\tilde x$, the error $\nabla f_i(x) - \nabla f(x)$ of a term is close to its error $\nabla f_i(\tilde x) - \nabla f(\tilde x)$ at the snapshot, which we know. Subtract the known error.

::: definition def:sgd-svrg (SVRG)
Let $f$ be a finite sum @eq:sgd-finite-sum. For a snapshot $\tilde x$ and a point $x$, the **SVRG** gradient with the index $i$ is
$$ v = \nabla f_i(x) - \nabla f_i(\tilde x) + \nabla f(\tilde x) . $$ {#eq:sgd-svrg-gradient}
The method SVRG runs in epochs. Each epoch computes $\nabla f(\tilde x)$, starts at $x_0 = \tilde x$, makes $m$ steps $x_{t+1} = x_t - \eta v_t$ with the gradient @eq:sgd-svrg-gradient at $x_t$ and a new uniform index $i_t$ at each step, and then sets a new snapshot.
:::

::: lean def:sgd-svrg
:::

::: algorithm alg:sgd-svrg (SVRG) {lean="none: the routine draws random indices, so its output is random and has no exact value to prove"}
Input: the terms $f_1, \dots, f_n$ with a rule for $\nabla f_i$, a start $\tilde x_0$, a step $\eta$, a count $m$ of inner steps, and a count $S$ of epochs.
1. set $\tilde x = \tilde x_0$
2. for $s = 1, \dots, S$:
3. | compute $\tilde g = \nabla f(\tilde x)$, at the cost of $n$ gradients of terms
4. | set $x = \tilde x$
5. | for $t = 0, \dots, m - 1$:
6. | | draw $i$ uniformly from $\{1, \dots, n\}$
7. | | set $x = x - \eta \big( \nabla f_i(x) - \nabla f_i(\tilde x) + \tilde g \big)$
8. | set $\tilde x = x$
9. return $\tilde x$
:::

An epoch costs $n + 2m$ gradients of terms. The function `SVRG` in `examples/C4/stochastic/` has the inner step

```go file=examples/C4/stochastic/stochastic.go region=svrg
i := r.Intn(p.N())
p.GradI(i, x, g1)
p.GradI(i, xt, g2)
for j := range x { // v = ∇f_i(x) − ∇f_i(x̃) + ∇f(x̃)
    x[j] -= eta * (g1[j] - g2[j] + mu[j])
}
```

Line 8 takes the last inner iterate as the new snapshot, as is usual in practice. The proof below uses a variant: the new snapshot is $x_t$ for an index $t$ drawn uniformly from $\{0, \dots, m - 1\}$.

::: proposition prop:sgd-svrg-variance (The SVRG gradient) {lean="none: the variance bound needs the co coercivity of smooth convex functions, which Mathlib does not have"}
Let each $f_i$ be convex and L-smooth, and let $x^*$ minimize $f$. The SVRG gradient @eq:sgd-svrg-gradient with a uniform index satisfies $\mathbb{E}\, v = \nabla f(x)$ and
$$ \mathbb{E} \lVert v \rVert^2 \le 4L \big( f(x) - f^* + f(\tilde x) - f^* \big) . $$ {#eq:sgd-svrg-variance}
:::

::: proof
The mean of $\nabla f_i(x) - \nabla f_i(\tilde x)$ is $\nabla f(x) - \nabla f(\tilde x)$ by @prop:sgd-unbiased, so $\mathbb{E}\, v = \nabla f(x)$. For the second claim we first show that for every $y$
$$ \frac1n \sum_{i=1}^n \lVert \nabla f_i(y) - \nabla f_i(x^*) \rVert^2 \le 2L \big( f(y) - f^* \big) . $$ {#eq:sgd-gradient-gap}
The function $\phi_i(z) = f_i(z) - f_i(x^*) - \langle \nabla f_i(x^*), z - x^* \rangle$ is convex and L-smooth, with $\nabla \phi_i(x^*) = 0$, so its minimum is $\phi_i(x^*) = 0$. By @eq:cvxf-sufficient-decrease, $0 \le \phi_i(y) - \frac{1}{2L} \lVert \nabla \phi_i(y) \rVert^2$, that is, $\lVert \nabla f_i(y) - \nabla f_i(x^*) \rVert^2 \le 2L \phi_i(y)$. The mean of the $\phi_i(y)$ is $f(y) - f^* - \langle \nabla f(x^*), y - x^* \rangle = f(y) - f^*$, which gives @eq:sgd-gradient-gap.

Now write $v = p + q$ with $p = \nabla f_i(x) - \nabla f_i(x^*)$ and $q = -\big( \nabla f_i(\tilde x) - \nabla f_i(x^*) - \nabla f(\tilde x) \big)$, where we used $\nabla f(x^*) = 0$. Then $\lVert v \rVert^2 \le 2 \lVert p \rVert^2 + 2 \lVert q \rVert^2$. The vector $-q$ is the random vector $u = \nabla f_i(\tilde x) - \nabla f_i(x^*)$ minus its mean $\nabla f(\tilde x)$. A variance is at most the mean square, so $\mathbb{E} \lVert q \rVert^2 \le \mathbb{E} \lVert u \rVert^2$ by @eq:sgd-variance-shortcut. Apply @eq:sgd-gradient-gap to $\mathbb{E} \lVert p \rVert^2$ with $y = x$ and to $\mathbb{E} \lVert u \rVert^2$ with $y = \tilde x$.
:::

So the mean square of the SVRG gradient vanishes when $x$ and $\tilde x$ tend to $x^*$, and a constant step can converge without the floor of @thm:sgd-constant-step.

## The linear rate

::: theorem thm:sgd-svrg-rate (Linear rate of SVRG) {lean="none: Mathlib has no convergence rates for variance reduced methods"}
Let each $f_i$ be convex and L-smooth, and let $f$ be strongly convex with the modulus $\mu$. Run SVRG with a step $\eta < 1/(2L)$, $m$ inner steps, and the new snapshot drawn uniformly from the inner iterates $x_0, \dots, x_{m-1}$. If
$$ \rho = \frac{1}{\mu \eta (1 - 2L\eta) m} + \frac{2L\eta}{1 - 2L\eta} < 1 , $$ {#eq:sgd-svrg-rho}
then the snapshots satisfy $\mathbb{E} f(\tilde x_s) - f^* \le \rho^s \big( f(\tilde x_0) - f^* \big)$.
:::

The plan of the proof (details in @exr:sgd-svrg-rate-proof):

1. In one epoch, expand $\lVert x_{t+1} - x^* \rVert^2$ as in @prop:sgd-one-step, with $v_t$ in place of the stochastic gradient. Use $\mathbb{E}\, v_t = \nabla f(x_t)$, convexity and @eq:sgd-svrg-variance. This gives $\mathbb{E} \lVert x_{t+1} - x^* \rVert^2 \le \mathbb{E} \lVert x_t - x^* \rVert^2 - 2\eta (1 - 2L\eta) \mathbb{E}(f(x_t) - f^*) + 4L\eta^2 (f(\tilde x) - f^*)$.
2. Sum over $t = 0, \dots, m - 1$ with $x_0 = \tilde x$. The mean of the $f(x_t)$ is the expected value of $f$ at the new snapshot. Bound $\lVert \tilde x - x^* \rVert^2 \le \frac{2}{\mu} (f(\tilde x) - f^*)$ by @eq:cvxf-strong-lower, and divide by $2\eta(1 - 2L\eta)m$.

The choice $\eta = 1/(10L)$ and $m = 50L/\mu$ gives $\rho = \frac14 + \frac14 = \frac12$. The ratio $\kappa = L/\mu$ plays the role of a condition number, with the constant $L$ of the terms.

::: corollary cor:sgd-total-cost (Cost of SVRG) {lean="none: the proof needs the convergence rate of SVRG, which Mathlib does not have"}
Under the conditions of @thm:sgd-svrg-rate, let $\kappa = L/\mu$, $\eta = 1/(10L)$ and $m \ge 50\kappa$. Then $\mathbb{E} f(\tilde x_s) - f^* \le \varepsilon \big( f(\tilde x_0) - f^* \big)$ after $s = \lceil \log_2(1/\varepsilon) \rceil$ epochs, at the cost of $(n + 2m) s$ gradients of terms. With $m = \lceil 50 \kappa \rceil$, this is $O\big( (n + \kappa) \log(1/\varepsilon) \big)$.
:::

::: proof
The number $\rho$ of @eq:sgd-svrg-rho decreases in $m$, and $m = 50\kappa$ gives $\rho = \frac12$. So $\rho^s \le 2^{-s} \le \varepsilon$. Each epoch costs $n + 2m \le n + 100\kappa + 2$ gradients of terms.
:::

Gradient descent with the step $1/L$ reduces the gap by the factor $1 - \mu/L$ in each step (@thm:gdes-strong-rate). It needs about $\kappa \log(1/\varepsilon)$ steps of $n$ gradients each, or $O(n \kappa \log(1/\varepsilon))$ gradients of terms. SVRG replaces the product $n\kappa$ by the sum $n + \kappa$. The constant $L$ of the terms can be larger than the constant $L_f$ of $f$, but by at most the factor $n$. So $n + \kappa \le n(1 + L_f/\mu)$, and SVRG is never worse in order.

@fig:sgd-svrg runs the three methods on the logistic regression of @sec:sgd-finite-sums. SVRG uses $\eta = 1/(10 L_{\max})$ and the practical $m = 2n$, so each epoch costs five passes. It needs $40$ passes to reach the gap $10^{-8}$, against $222$ for gradient descent.

::: figure fig:sgd-svrg {fig=c4-sgd-svrg width=1}
The gap $f(x) - f^*$ on logistic regression with $n = 1000$ samples in $\mathbb{R}^{10}$ and $\lambda = 10^{-3}$, against the number of passes over the data, on a logarithmic scale. SGD with the step $0.1$ falls in a few passes and then stays between $2.0 \cdot 10^{-4}$ and $8.1 \cdot 10^{-3}$. Gradient descent with the step $1/L$ reaches $10^{-4}$ after $87$ passes and $10^{-8}$ after $222$. SVRG with $\eta = 1/(10 L_{\max})$ and epochs of $m = 2n$ steps, marked by dots, reaches $10^{-4}$ after $15$ passes, $10^{-8}$ (dotted) after $40$, and $6.9 \cdot 10^{-13}$ after $60$.
:::

SVRG computes a full gradient at each snapshot. Two other methods avoid this, at the price of memory. SAG keeps in a table the last gradient computed for each term, and steps along the mean of the table [@schmidt2017]. SAGA uses the table as SVRG uses the snapshot: with the table $y_1, \dots, y_n$, its gradient $\nabla f_i(x) - y_i + \frac1n \sum_j y_j$ is unbiased [@defazio2014]. In general both store $n$ vectors. For linear models each $\nabla f_i$ is a multiple of $a_i$, so the table holds $n$ numbers. Both have linear rates with a cost of the order $(n + \kappa) \log(1/\varepsilon)$.

::: check chk:sgd-svrg
Let $L = 1$ and $\mu = 0.01$, and take $\eta = 0.1$ and $m = 5000$ in @thm:sgd-svrg-rate. Compute $\rho$. With $n = 10^5$, how many gradients of terms does SVRG need to reduce the gap by $10^{-6}$? How many does gradient descent need, by the factor $1 - \mu/L$ for each step?
:::
