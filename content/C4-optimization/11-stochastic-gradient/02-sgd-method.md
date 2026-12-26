---
title: Stochastic gradient descent
---

Gradient descent steps along $-\nabla f(x_k)$. The stochastic method steps along the gradient of one random term, which costs $n$ times less and is right on average.

## The method

::: definition def:sgd-method (Stochastic gradient descent)
Let $f$ be a finite sum @eq:sgd-finite-sum. **Stochastic gradient descent**, or SGD, starts at $x_0$ with steps $\alpha_0, \alpha_1, \dots > 0$ fixed in advance. At each step $k = 0, 1, 2, \dots$ it draws an index $i_k$ uniformly from $\{1, \dots, n\}$, independently of the earlier indices, and sets
$$ x_{k+1} = x_k - \alpha_k \nabla f_{i_k}(x_k) . $$ {#eq:sgd-step}
:::

::: lean def:sgd-method
:::

::: algorithm alg:sgd-basic (Stochastic gradient descent) {lean="none: the routine draws random indices, so its output is random and has no exact value to prove"}
Input: the terms $f_1, \dots, f_n$ with a rule for $\nabla f_i$, a start $x_0$, the steps $\alpha_k$, a count of steps $K$, and a source of random indices.
1. set $x = x_0$
2. for $k = 0, 1, \dots, K - 1$:
3. | draw $i$ uniformly from $\{1, \dots, n\}$
4. | set $x = x - \alpha_k \nabla f_i(x)$
5. return $x$
:::

The function `SGD` in `examples/C4/stochastic/` has the loop body

```go file=examples/C4/stochastic/stochastic.go region=sgd
i := r.Intn(p.N()) // one term, chosen uniformly and independently of the past
p.GradI(i, x, g)   // the stochastic gradient g = ∇f_i(x_k)
a := step(k)
for j := range x {
    x[j] -= a * g[j]
}
```

The iterate $x_k$ is a random vector: it depends on the indices $i_0, \dots, i_{k-1}$ and on nothing else. We study the expected error $\mathbb{E} \lVert x_k - x^* \rVert^2$ and the expected gap $\mathbb{E} f(x_k) - f^*$, means over all runs.

These means are finite sums too. The first $k + 1$ indices form a sequence $(i_0, \dots, i_k)$ with $n^{k+1}$ possible values, all with the probability $n^{-k-1}$, and $\mathbb{E}$ is the mean over these sequences. To compute the mean of an expression in $x_k$ and $i_k$, we can sum over the last index $i_k$ first. For each fixed $i_0, \dots, i_{k-1}$ the point $x_k$ is fixed, and the mean over $i_k$ of $\nabla f_{i_k}(x_k)$ is $\nabla f(x_k)$ by @prop:sgd-unbiased. Then the mean over the other indices gives
$$ \mathbb{E}\, \nabla f_{i_k}(x_k) = \mathbb{E}\, \nabla f(x_k) , \qquad \mathbb{E} \langle \nabla f_{i_k}(x_k), v_k \rangle = \mathbb{E} \langle \nabla f(x_k), v_k \rangle $$ {#eq:sgd-last-index}
for every vector $v_k$ that depends on $i_0, \dots, i_{k-1}$ only. In the language of P1 this is a conditional expectation, and the Link section at the end of the chapter makes the connection.

## The mean example

On the mean example of @sec:sgd-finite-sums everything can be computed. A step of SGD moves $x_k$ toward the number $a_{i_k}$:
$$ x_{k+1} = (1 - \alpha_k) x_k + \alpha_k a_{i_k} . $$

::: proposition prop:sgd-mean-example (SGD on the mean of n numbers) {lean="none: the claim is about expected values over random index sequences, which needs probability that is long to set up in Lean"}
Run SGD on the mean example from $x_0$, and let $e_0 = (x_0 - \bar a)^2$.

1. With the steps $\alpha_k = 1/(k + 1)$, the iterate $x_k$ for $k \ge 1$ is the mean $\frac1k (a_{i_0} + \dots + a_{i_{k-1}})$ of the numbers drawn so far, and $\mathbb{E} (x_k - \bar a)^2 = \sigma^2/k$.
2. With a constant step $0 < \alpha < 2$, for each $k \ge 0$
$$ \mathbb{E} (x_k - \bar a)^2 = (1 - \alpha)^{2k} e_0 + F \big( 1 - (1 - \alpha)^{2k} \big) , \qquad F = \frac{\alpha \sigma^2}{2 - \alpha} . $$ {#eq:sgd-mean-floor}
:::

::: proof
For part 1, the first step has $\alpha_0 = 1$ and gives $x_1 = a_{i_0}$, whatever $x_0$ is. If $x_k$ is the mean of $k$ numbers, then $x_{k+1} = \frac{k}{k+1} x_k + \frac{1}{k+1} a_{i_k}$ is the mean of $k + 1$ numbers. The numbers $a_{i_0}, a_{i_1}, \dots$ are independent, each with the mean $\bar a$ and the variance $\sigma^2$. The variance of a sum of independent random variables is the sum of their variances (@thm:rvr-independent), and the factor $1/k$ divides it by $k^2$ (@prop:rvr-var-linear). So the mean of $k$ of them has the variance $k \sigma^2/k^2 = \sigma^2/k$.

For part 2, let $d_k = x_k - \bar a$ and $z_k = a_{i_k} - \bar a$. Then $d_{k+1} = (1 - \alpha) d_k + \alpha z_k$, and
$$ d_{k+1}^2 = (1 - \alpha)^2 d_k^2 + 2 \alpha (1 - \alpha) d_k z_k + \alpha^2 z_k^2 . $$
Sum over the last index $i_k$ first. The number $z_k$ has the mean $0$ and the mean square $\sigma^2$, and $d_k$ does not depend on $i_k$. So $\mathbb{E}\, d_k z_k = 0$ and $\mathbb{E}\, d_{k+1}^2 = (1 - \alpha)^2 \mathbb{E}\, d_k^2 + \alpha^2 \sigma^2$. The number $F$ is the fixed point of this recursion, since $(1 - (1 - \alpha)^2) F = \alpha (2 - \alpha) F = \alpha^2 \sigma^2$. So $\mathbb{E}\, d_{k+1}^2 - F = (1 - \alpha)^2 (\mathbb{E}\, d_k^2 - F)$, and induction gives @eq:sgd-mean-floor.
:::

@fig:sgd-mean shows two runs on $1000$ numbers drawn from the uniform law on $[-1, 1]$. With $\alpha_k = 1/(k + 1)$ the first step jumps to the first number drawn, and the run then follows the running mean. With $\alpha = 0.1$ the run forgets $x_0$ in about $30$ steps and then moves at random around $\bar a$, with a standard deviation near $\sqrt{F} = 0.132$.

::: figure fig:sgd-mean {fig=c4-sgd-mean width=1}
SGD on the mean of $1000$ numbers with $\bar a = -0.0362$ and $\sigma^2 = 0.329$, from $x_0 = 3$, with the same random indices for both runs. With the steps $\alpha_k = 1/(k + 1)$, $x_k$ is the mean of the first $k$ numbers drawn, and $x_{100} = -0.0211$. With the constant step $\alpha = 0.1$, the run moves around $\bar a$ and does not settle. The dashed lines mark $\bar a \pm \sqrt{F}$ with the noise floor $F = 0.0173$ of @eq:sgd-mean-floor.
:::

## Two phases

The formula @eq:sgd-mean-floor has two parts. The part $(1 - \alpha)^{2k} e_0$ is what gradient descent with the step $\alpha$ would do: $f$ has $L = \mu = 1$, and each exact step multiplies $x - \bar a$ by $1 - \alpha$. The part $F$ is the price of the noise. It is a floor: the error tends to $F$, not to $0$. So a run with a constant step has two phases. In the first, the error falls at the linear rate of gradient descent. In the second, it stays near $F$.

The step sets both phases. The floor $F = \alpha \sigma^2/(2 - \alpha)$ is about $\alpha \sigma^2/2$, proportional to $\alpha$. The first phase ends when $(1 - \alpha)^{2k} e_0 = F$, after about $\log(e_0/F)/(2\alpha)$ steps. @fig:sgd-two-phases shows this for three steps. A step ten times smaller gives a floor ten times lower, and takes more than ten times longer to reach it, since $\log(e_0/F)$ also grows (@exr:sgd-floor).

::: figure fig:sgd-two-phases {fig=c4-sgd-two-phases width=1}
The mean square error $\mathbb{E}(x_k - \bar a)^2$ of SGD on the mean example of @fig:sgd-mean, from $e_0 = 9.22$, against $k$ on logarithmic scales. The solid curves are the formula @eq:sgd-mean-floor for the constant steps $\alpha = 0.1$, $0.01$ and $0.001$, and the dots are means over $1000$ runs. Each curve falls like gradient descent and then stops at its floor $F$ (dotted). The dashed line is $\sigma^2/k$, the error of the steps $1/(k + 1)$, which reaches each floor somewhat before the constant step does.
:::

The steps $1/(k + 1)$ do better than any constant step. Their error $\sigma^2/k$ goes to $0$, and at step $k$ it is about twice the floor $\alpha \sigma^2/2$ of the constant step $\alpha = 1/k$. A step that decreases with $k$ moves through the floors of all the constant steps.

How fast may the steps decrease? Robbins and Monro answered this in 1951 for a root of a function observed with noise [@robbins1951].

::: definition def:sgd-robbins-monro (Robbins-Monro conditions)
Steps $\alpha_k > 0$ satisfy the **Robbins-Monro conditions** if
$$ \sum_{k=0}^\infty \alpha_k = \infty \quad \text{and} \quad \sum_{k=0}^\infty \alpha_k^2 < \infty . $$ {#eq:sgd-robbins-monro}
:::

::: lean def:sgd-robbins-monro
:::

The first condition lets the iterates travel any distance, so that the start is forgotten: on the mean example, $\prod_k (1 - \alpha_k)^2 \to 0$. The second keeps the total noise finite: the noise adds $\alpha_k^2 \sigma^2$ to the error at step $k$. Robbins and Monro proved that their method converges in mean square under @eq:sgd-robbins-monro and bounds on the function. On the mean example this follows from the recursion of the proof of @prop:sgd-mean-example, and @exr:sgd-robbins-monro-paper asks for it.

::: check chk:sgd-method
Take the mean example with the numbers $0, 1, 5$, the start $x_0 = 10$ and the indices $3, 1, 3$, which draw the numbers $5, 0, 5$. Compute $x_1, x_2, x_3$ with the steps $\alpha_k = 1/(k + 1)$ and with the constant step $\alpha = \frac12$. Which run ends nearer to $\bar a = 2$? Compute the floor $F$ for $\alpha = \frac12$.
:::
