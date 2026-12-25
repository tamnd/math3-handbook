---
title: Finite sums and stochastic gradients
---

Most problems of fitting a model to data have the same form: the function to minimize is a mean over the data, with one term for each sample.

## Finite sums

::: definition def:sgd-finite-sum (Finite-sum problem)
A **finite-sum problem** is the problem to minimize
$$ f(x) = \frac1n \sum_{i=1}^n f_i(x) $$ {#eq:sgd-finite-sum}
over $x \in \mathbb{R}^d$, where each term $f_i \colon \mathbb{R}^d \to \mathbb{R}$ is differentiable. We write $x^*$ for a minimizer and $f^* = f(x^*)$.
:::

::: lean def:sgd-finite-sum
:::

The gradient of $f$ is the mean of the gradients of the terms, $\nabla f(x) = \frac1n \sum_i \nabla f_i(x)$. So one gradient of $f$ costs $n$ gradients of terms. We count the work of all methods in this chapter in gradients of terms. One *pass* over the data is $n$ of them, the cost of one gradient of $f$.

Least squares is a finite sum. Let $a_1, \dots, a_n \in \mathbb{R}^d$ be the rows of a matrix $A$ and $b \in \mathbb{R}^n$. Then
$$ f(x) = \frac{1}{2n} \lVert Ax - b \rVert^2 = \frac1n \sum_{i=1}^n \frac12 \big( \langle a_i, x \rangle - b_i \big)^2 , \qquad \nabla f_i(x) = \big( \langle a_i, x \rangle - b_i \big) a_i . $$
The Hessian of $f$ is $A^{\mathsf T} A / n$, so $f$ is L-smooth with $L = \lambda_{\max}(A^{\mathsf T} A)/n$. The term $f_i$ has the Hessian $a_i a_i^{\mathsf T}$ and is L-smooth with the constant $\lVert a_i \rVert^2$. The problem of @fig:sgd-opening has $n = 1000$ rows in $\mathbb{R}^{10}$, $L = 0.341$ and $\mu = 0.0208$, the smallest eigenvalue of the Hessian.

The general case is **empirical risk minimization**. We have samples $(a_i, y_i)$ for $i = 1, \dots, n$, a model with the parameters $x$, and a loss $\ell(x; a, y) \ge 0$ that measures the error of the model on the sample $(a, y)$. The empirical risk is the mean loss $\frac1n \sum_i \ell(x; a_i, y_i)$, a finite sum with $f_i(x) = \ell(x; a_i, y_i)$. A penalty such as $\frac{\lambda}{2} \lVert x \rVert^2$ can go into each term.

## Stochastic gradients

::: definition def:sgd-stochastic-gradient (Stochastic gradient)
Let $f$ be a finite sum @eq:sgd-finite-sum, and let the index $i$ be uniform on $\{1, \dots, n\}$, so that each index has the probability $1/n$. The **stochastic gradient** of $f$ at $x$ is the [[random-variable-school|random variable]] $\nabla f_i(x)$. Its variance at $x$ is
$$ \sigma^2(x) = \frac1n \sum_{i=1}^n \lVert \nabla f_i(x) - \nabla f(x) \rVert^2 . $$ {#eq:sgd-variance}
:::

::: lean def:sgd-stochastic-gradient
:::

The stochastic gradient costs one gradient of a term. It is a random vector, and we write $\mathbb{E}$ for the [[expected-value|expected value]] over the random index, or later over all the random indices of a run.

::: proposition prop:sgd-unbiased (The stochastic gradient is unbiased)
For each $x$, $\mathbb{E}\, \nabla f_i(x) = \nabla f(x)$ and
$$ \mathbb{E} \lVert \nabla f_i(x) - \nabla f(x) \rVert^2 = \sigma^2(x) = \frac1n \sum_{i=1}^n \lVert \nabla f_i(x) \rVert^2 - \lVert \nabla f(x) \rVert^2 . $$ {#eq:sgd-variance-shortcut}
:::

::: proof
Each index has the probability $1/n$, so $\mathbb{E}\, \nabla f_i(x) = \frac1n \sum_i \nabla f_i(x)$, which is $\nabla f(x)$. The first equality of @eq:sgd-variance-shortcut is the definition @eq:sgd-variance. For the second, expand $\lVert \nabla f_i(x) - \nabla f(x) \rVert^2 = \lVert \nabla f_i(x) \rVert^2 - 2 \langle \nabla f_i(x), \nabla f(x) \rangle + \lVert \nabla f(x) \rVert^2$ and take the mean over $i$. The middle term has the mean $-2 \lVert \nabla f(x) \rVert^2$ by the first part. This is the shortcut rule $\operatorname{Var} X = \mathbb{E} X^2 - (\mathbb{E} X)^2$ of @thm:rvr-shortcut, applied to each entry and added.
:::

::: lean prop:sgd-unbiased
:::

So the stochastic gradient is right on average: it is an unbiased estimate of $\nabla f(x)$. Its error is measured by $\sigma^2(x)$. At a minimizer $\nabla f(x^*) = 0$, and @eq:sgd-variance-shortcut gives $\sigma^2(x^*) = \frac1n \sum_i \lVert \nabla f_i(x^*) \rVert^2$. This is positive unless $\nabla f_i(x^*) = 0$ for every $i$, which happens when a least squares problem fits all its rows exactly.

Let $a_1, \dots, a_n$ be numbers and $f_i(x) = \frac12 (x - a_i)^2$ on $\mathbb{R}$. Then $f(x) = \frac{1}{2n} \sum_i (x - a_i)^2$ is minimal at the mean $\bar a = \frac1n \sum_i a_i$, and $\nabla f_i(x) - \nabla f(x) = \bar a - a_i$. So $\sigma^2(x) = \frac1n \sum_i (a_i - \bar a)^2$ for every $x$: the variance of the stochastic gradient is the variance $\sigma^2$ of the numbers, the same at all points. We call this problem the *mean example*.

::: check chk:sgd-finite-sums
Take the mean example with the numbers $0, 1, 5$. Find $\bar a$ and $\sigma^2$. At $x = 1$, list the three stochastic gradients and check @prop:sgd-unbiased and @eq:sgd-variance-shortcut. Which term pulls the hardest at $x = \bar a$?
:::

## Logistic regression

Let the samples be $(a_i, y_i)$ with $a_i \in \mathbb{R}^d$ and the labels $y_i \in \{-1, 1\}$. A linear model predicts the label $\operatorname{sign} \langle a, x \rangle$. Logistic regression gives each label a probability: the label $y$ of $a$ has the probability $1/(1 + e^{-y \langle a, x \rangle})$. This is the [[logistic-function|logistic function]] of S24 at $y \langle a, x \rangle$ (@def:twf-logistic), and the probabilities of the two labels add up to $1$ by @prop:twf-logistic. The quantity $m = y \langle a, x \rangle$ is the margin of the sample. It is positive when the model predicts the right label, and large when it does so with confidence.

::: definition def:sgd-logistic-loss (Logistic loss)
The **logistic loss** of the margin $m$ is $\ell(m) = \log(1 + e^{-m})$. Logistic regression with the penalty $\lambda \ge 0$ minimizes the finite sum
$$ f(x) = \frac1n \sum_{i=1}^n f_i(x) , \qquad f_i(x) = \log\big( 1 + e^{-y_i \langle a_i, x \rangle} \big) + \frac{\lambda}{2} \lVert x \rVert^2 . $$ {#eq:sgd-logistic}
:::

::: lean def:sgd-logistic-loss
:::

The loss $\ell(m)$ is minus the logarithm of the probability of the right label. So, for $\lambda = 0$, logistic regression chooses the parameters under which the observed labels are the most probable. @fig:sgd-logistic compares it with the loss that counts the mistakes and with the hinge loss $\max(0, 1 - m)$ of support vector machines. The count of mistakes has the derivative $0$ wherever it is differentiable, so gradient methods cannot use it. The logistic loss is a smooth convex bound for it, up to the factor $1/\log 2$.

::: figure fig:sgd-logistic {fig=c4-sgd-logistic width=1}
Three losses against the margin $m = y \langle a, x \rangle$. The loss that counts mistakes is $1$ for $m \le 0$ and $0$ for $m > 0$. The hinge loss $\max(0, 1 - m)$ is convex with a corner at $m = 1$. The logistic loss $\log(1 + e^{-m})$ is convex and smooth, equal to $\log 2 = 0.693$ at $m = 0$ with the slope $-\frac12$ there. It lies above $\max(0, -m)$, and at most $\log 2$ above it.
:::

::: proposition prop:sgd-logistic-gradient (Gradient of the logistic loss)
The logistic loss has the derivatives $\ell'(m) = -1/(1 + e^{m})$ and $\ell''(m) = 1/\big((1 + e^m)(1 + e^{-m})\big)$, with $0 < \ell''(m) \le \frac14$. The terms of @eq:sgd-logistic have, with $m_i = y_i \langle a_i, x \rangle$,
$$ \nabla f_i(x) = -\frac{y_i}{1 + e^{m_i}} \, a_i + \lambda x , \qquad \nabla^2 f_i(x) = \ell''(m_i) \, a_i a_i^{\mathsf T} + \lambda I . $$ {#eq:sgd-logistic-gradient}
:::

::: proof
The derivative of $\log(1 + e^{-m})$ is $-e^{-m}/(1 + e^{-m}) = -1/(1 + e^m)$. Its derivative is $e^m/(1 + e^m)^2$, which equals $1/\big((1 + e^m)(1 + e^{-m})\big)$. The denominator is $2 + e^m + e^{-m} \ge 4$, so $0 < \ell''(m) \le \frac14$. By the chain rule the gradient of $\ell(y_i \langle a_i, x \rangle)$ is $\ell'(m_i) y_i a_i$, and its Hessian is $\ell''(m_i) y_i^2 a_i a_i^{\mathsf T}$ with $y_i^2 = 1$. The penalty adds $\lambda x$ and $\lambda I$.
:::

::: lean prop:sgd-logistic-gradient
:::

The gradient of a term is a multiple of $a_i$, plus the penalty. A sample with a large margin moves $x$ little.

::: proposition prop:sgd-logistic-convex (Logistic regression is convex and smooth) {lean="none: the smoothness constant of the sum needs the largest eigenvalue of a matrix, which is long to link to smoothness in Lean"}
Each term $f_i$ of @eq:sgd-logistic is convex and L-smooth with the constant $\lVert a_i \rVert^2/4 + \lambda$. The sum $f$ is L-smooth with $L = \lambda_{\max}(A^{\mathsf T} A)/(4n) + \lambda$, where $A$ has the rows $a_i$. When $\lambda > 0$, each $f_i$ and $f$ are strongly convex with the modulus $\lambda$.
:::

::: proof
For a unit vector $u$, $u^{\mathsf T} a_i a_i^{\mathsf T} u = \langle a_i, u \rangle^2 \le \lVert a_i \rVert^2$. So @eq:sgd-logistic-gradient gives $\lambda I \preceq \nabla^2 f_i(x) \preceq (\lVert a_i \rVert^2/4 + \lambda) I$. The mean of the Hessians satisfies $\nabla^2 f(x) \preceq \frac{1}{4n} \sum_i a_i a_i^{\mathsf T} + \lambda I = \frac{1}{4n} A^{\mathsf T} A + \lambda I$. Convexity follows from @prop:cvxf-hessian-test, and the smoothness and the strong convexity from @prop:cvxf-hessian-bounds.
:::

The bound $\frac14$ on $\ell''$ is attained only at $m = 0$, and $\ell''(m)$ is small for large margins. So the strong convexity comes from the penalty, and $\lambda$ is often small. The logistic problem of @fig:sgd-svrg has $n = 1000$ samples in $\mathbb{R}^{10}$ and $\lambda = 10^{-3}$. Its constants are $L = 0.0839$ for $f$ and $L_{\max} = \max_i \lVert a_i \rVert^2/4 + \lambda = 0.552$ for the terms, and $\mu \ge \lambda = 10^{-3}$.

::: check chk:sgd-logistic
Take one sample with $a = (1, 2)$ and $y = -1$, and let $\lambda = 0$. At $x = (1, 0)$, compute the margin, the loss and the gradient by @eq:sgd-logistic-gradient. Does a small step along the negative gradient raise or lower the margin?
:::
