---
title: Newton's method and IRLS
---

The log-likelihood @eq:clf-loglik has no closed-form maximizer. Its Hessian is known and negative definite, so Newton's method is the natural choice. Each Newton step turns out to be a weighted least squares fit.

## Newton's step as least squares

Let $X$ have full column rank, and let $\beta$ be the current point with $\eta_i = x_i^T \beta$, $p_i = \sigma(\eta_i)$ and $w_i = p_i (1 - p_i) > 0$. The working response is
$$ z_i = \eta_i + \frac{y_i - p_i}{w_i} . $$

::: theorem thm:clf-irls-newton (Newton's step is a weighted least squares fit)
The Newton step $\beta^+ = \beta - (\nabla^2 \ell(\beta))^{-1} \nabla \ell(\beta)$ for the log-likelihood @eq:clf-loglik is the unique minimizer of
$$ \sum_{i=1}^n w_i \big( z_i - x_i^T b \big)^2 , \qquad \text{that is} \qquad \beta^+ = (X^T W X)^{-1} X^T W z . $$
:::

::: proof
By @eq:clf-gradient, the Newton step is $\beta^+ = \beta + (X^T W X)^{-1} X^T (y - p)$. Since $W z = W X \beta + (y - p)$, we have $X^T W z = X^T W X \beta + X^T (y - p)$, and so $(X^T W X)^{-1} X^T W z = \beta^+$. The weighted sum of squares is a strictly convex quadratic in $b$, because $X^T W X$ is positive definite. Its minimizer solves the normal equations $X^T W X \, b = X^T W z$, which is $\beta^+$.
:::

::: lean thm:clf-irls-newton
:::

So Newton's method refits a weighted least squares problem at each step, with weights and working responses taken from the last fit. This is [[iteratively-reweighted-least-squares|iteratively reweighted least squares]] (IRLS). Chapter 2 used the same name in @def:linm-irls, where the weights come from the residuals. Here they come from the variance $p_i (1 - p_i)$ of $Y_i$.

The Hessian $-X^T W X$ does not depend on $y$, so it equals its own expected value, the negative Fisher information. Newton's method is then the same as [[fisher-scoring|Fisher scoring]] (@prop:mle-fisher-scoring). The same holds for every exponential family in its natural parameter.

We also allow a ridge penalty, which the end of this section needs. Let $D$ be the diagonal matrix with $D_{11} = 0$ and $D_{jj} = 1$ for $j \ge 2$, so that the intercept is not penalized, and put
$$ \ell_\lambda(\beta) = \ell(\beta) - \tfrac{\lambda}{2} \beta^T D \beta , \qquad \lambda \ge 0 . $$ {#eq:clf-ridge}
The same computation shows that the Newton step for $\ell_\lambda$ solves $(X^T W X + \lambda D) \beta^+ = X^T W z$.

::: algorithm alg:clf-irls (IRLS for the logistic model)
Input: an $n \times q$ matrix $X$ with first column 1, classes $y_i \in \{0, 1\}$, a penalty $\lambda \ge 0$, a tolerance $\varepsilon$ and a step limit.
1. Set $\beta = 0$.
2. For each $i$, compute $\eta_i = x_i^T \beta$, $p_i = \sigma(\eta_i)$, $w_i = p_i (1 - p_i)$ and $u_i = w_i z_i = w_i \eta_i + y_i - p_i$.
3. Form $A = X^T W X + \lambda D$ and $b = X^T u$.
4. Solve $A \beta^+ = b$ by Cholesky, and set $\beta = \beta^+$.
5. Stop when $|\nabla \ell_\lambda(\beta)| < \varepsilon$ or at the step limit. Otherwise go to step 2.
:::

Each step costs $O(n q^2)$ operations to form $A$ and $O(q^3)$ to solve. The function `IRLS` does steps 2 to 4 as follows.

```go file=examples/C5/classify/logistic.go region=clf-irls
A := make([][]float64, q)
for a := range A {
    A[a] = make([]float64, q)
    if a > 0 {
        A[a][a] = lambda
    }
}
b := make([]float64, q)
for i, x := range D {
    eta := dot(beta, x)
    p := Sigmoid(eta)
    w := p * (1 - p)
    u := w*eta + float64(y[i]) - p // u_i = w_i z_i
    for a := 0; a < q; a++ {
        b[a] += x[a] * u
        for c := 0; c < q; c++ {
            A[a][c] += w * x[a] * x[c]
        }
    }
}
next, err := solve(A, b)
```

## Quadratic convergence

On the 10 mean measurements of the 400 training tumours, IRLS starts at $\ell(0) = -400 \log 2 = -277.26$. After 10 steps it reaches $\ell(\hat\beta) = -54.0822$ with a gradient of norm about $10^{-13}$. The gradient norms of steps 6 to 9 are $0.414$, $2.13 \times 10^{-2}$, $6.27 \times 10^{-5}$ and $5.17 \times 10^{-10}$. Each is about 0.13 times the square of the one before, the quadratic convergence of @thm:qnwt-local-quadratic.

Gradient ascent needs no Hessian. Since $X^T W X \preceq \frac14 X^T X$, the step $4 / \lambda_{\max}(X^T X)$ is safe. Its error $\ell(\hat\beta) - \ell$ is still 23.0 after 10 steps, 5.81 after 100 and 0.090 after 100000. The collinear radius, perimeter and area make the Hessian badly conditioned, and gradient steps crawl along its flat direction. @fig:clf-newton compares the two methods.

::: figure fig:clf-newton {fig=c5-clf-newton width=0.95}
The error $\ell(\hat\beta) - \ell$ after $s$ steps against $s + 1$, both on log scales, for the 10 mean measurements of the training tumours. IRLS (filled dots) falls from 223 to below $10^{-9}$ in 8 steps. Gradient ascent (line) is still at 0.090 after 100000 steps.
:::

## The first step

At $\beta = 0$ every $p_i$ is $1/2$ and every $w_i$ is $1/4$, so $z_i = 4 (y_i - \frac12)$. The weights are equal, and by @thm:clf-irls-newton the first step is an ordinary least squares fit of $z_i$ on $X$. That fit already finds the direction of LDA.

::: proposition prop:clf-first-step (The first IRLS step points along LDA)
Let there be two classes with means $\hat\mu_0 \ne \hat\mu_1$, and let the within-class matrix $S_W$ of @sec:clf-lda be positive definite. Then the slopes of the first IRLS step from $\beta = 0$, with $\lambda = 0$, are $c \, S_W^{-1} (\hat\mu_1 - \hat\mu_0)$ for a number $c > 0$.
:::

::: proof
Write $x_i$ for the measurements without the leading 1, and put $d = \hat\mu_1 - \hat\mu_0$ and $m = n_0 n_1 / n$. With an intercept, the least squares slopes $\gamma$ for a response $r_i$ solve $S \gamma = \sum_i (x_i - \bar x) r_i$, where $S = \sum_i (x_i - \bar x)(x_i - \bar x)^T$. Write $x_i - \bar x = (x_i - \hat\mu_{y_i}) + (\hat\mu_{y_i} - \bar x)$. The cross terms vanish, because the deviations inside each class sum to zero, so $S = S_W + B$. By @prop:clf-fisher-lda, $B = m \, d d^T$, and $S$ is positive definite.

For $r_i = 4 y_i - 2$, the constant $-2$ drops out because $\sum_i (x_i - \bar x) = 0$. The right side is then $4 n_1 (\hat\mu_1 - \bar x) = 4 m d$. Put $v = S_W^{-1} d$. Then
$$ S v = S_W v + m \, d \, (d^T v) = (1 + m \, d^T S_W^{-1} d) \, d , $$
so $\gamma = 4 m \, v / (1 + m \, d^T S_W^{-1} d)$. Since $d^T S_W^{-1} d > 0$, the factor $c$ is positive.
:::

::: lean prop:clf-first-step
:::

So the first step is Fisher's direction of @sec:clf-lda with a least squares intercept. On the training tumours it raises $\ell$ from $-277.26$ to $-117.40$. Its intercept differs from the LDA threshold, but its rule calls each of the 569 tumours the same as LDA does, with 29 training errors and 9 test errors. The later steps turn the direction, and the maximum likelihood rule makes 24 training errors and 12 test errors (@sec:clf-logistic). A better fit to the training set does not promise a better test error.

## Separated classes and the ridge

With all 30 measurements the classes are separated (@sec:clf-logistic), and IRLS cannot converge. Its iterates move out along a separating direction. The log-likelihood is $-0.64$ after 10 steps, $-3.0 \times 10^{-5}$ after 20 and $-1.3 \times 10^{-9}$ after 30, and each step multiplies it by about $0.37 \approx e^{-1}$. Far out, $\ell$ behaves like $-c \, e^{-a t}$ along the direction, and a Newton step on that function moves $t$ by $1/a$. The gradient test then stops the program at step 32 with $|\beta| = 7378$. There a small gradient does not mean a maximum.

A ridge penalty $\lambda > 0$, as in the ridge regression of Chapter 4 (@eq:rgl-ridge), cures this. The penalized $\ell_\lambda$ of @eq:clf-ridge is strictly concave. It tends to $-\infty$ as $|\beta| \to \infty$: the penalty takes care of the slopes, and the two classes take care of the intercept. So $\ell_\lambda$ has a unique maximizer. With $\lambda = 1$, IRLS on the 30 measurements stops after 9 steps with $|\beta| = 3.63$, and the fitted rule makes 2 errors on the 169 test tumours. With $\lambda = 0.1$ and $\lambda = 10$ it also makes 2. This is the best test result in the chapter. Chapter 4 chose its weight on a test set (@sec:rgl-choose), and the next chapter chooses such weights by cross-validation.

## Many classes

::: definition def:clf-softmax (Softmax function and multinomial logistic model)
The **softmax function** maps $\eta \in \mathbb{R}^K$ to the probability vector with entries
$$ \operatorname{softmax}(\eta)_k = \frac{e^{\eta_k}}{\sum_{l=1}^K e^{\eta_l}} . $$
The **multinomial logistic model** for classes $y_i \in \{1, \dots, K\}$ has coefficient vectors $\beta_1, \dots, \beta_K \in \mathbb{R}^q$, and says that the $Y_i$ are independent with $P(Y_i = k) = p_{ik} = \operatorname{softmax}(\eta_i)_k$, where $\eta_{ik} = x_i^T \beta_k$.
:::

::: lean def:clf-softmax
:::

Adding the same vector to every $\beta_k$ does not change the probabilities, so the model needs a constraint or a penalty. We use the penalty $\frac{\lambda}{2} \sum_k |\beta_k|^2$ on all coefficients, which picks one solution. For $K = 2$ with $\beta_1 = 0$, class 2 plays the role of $y = 1$ in the logistic model. The log-likelihood
$$ \ell(\beta_1, \dots, \beta_K) = \sum_{i=1}^n \Big( \eta_{i y_i} - \log \sum_{l=1}^K e^{\eta_{il}} \Big) $$
contains the [[log-sum-exp|log-sum-exp]] function of C4. With the penalty we maximize $\ell_\lambda = \ell - \frac{\lambda}{2} \sum_k |\beta_k|^2$, as in @eq:clf-ridge but with the intercepts penalized too.

::: proposition prop:clf-softmax-hessian (The Hessian of the multinomial log-likelihood) {lean="none: this library has the gradient and the concavity, but not that the formula gives the second derivatives"}
The gradient of $\ell$ in $\beta_k$ is $\sum_i (\mathbf{1}\{y_i = k\} - p_{ik}) \, x_i$. The block $(k, l)$ of the Hessian is
$$ \frac{\partial^2 \ell}{\partial \beta_k \, \partial \beta_l^T} = -\sum_{i=1}^n p_{ik} (\delta_{kl} - p_{il}) \, x_i x_i^T . $$
The Hessian is negative semidefinite, so $\ell$ is concave.
:::

The proof is @exr:clf-softmax-hessian. With the penalty, the Newton step solves a linear system with the matrix $H + \lambda I$, where $-H$ is this Hessian.

::: algorithm alg:clf-softmax-newton (Newton's method for the multinomial logistic model)
Input: an $n \times q$ matrix $X$ with first column 1, classes $y_i \in \{1, \dots, K\}$, a penalty $\lambda > 0$, a tolerance $\varepsilon$ and a step limit.
1. Set every $\beta_k = 0$.
2. For each $i$, compute $\eta_{ik} = x_i^T \beta_k$, and $p_{ik}$ by the softmax after subtracting $\max_k \eta_{ik}$ from each $\eta_{ik}$.
3. Form the gradient $g$ with blocks $g_k = \sum_i (\mathbf{1}\{y_i = k\} - p_{ik}) x_i - \lambda \beta_k$.
4. Form the $Kq \times Kq$ matrix $H + \lambda I$ with the blocks of @prop:clf-softmax-hessian, without their minus sign.
5. Solve $(H + \lambda I) d = g$ by Cholesky, and add the block $d_k$ to $\beta_k$ for each $k$.
6. Stop when $|g| < \varepsilon$ or at the step limit. Otherwise go to step 2.
:::

Step 4 costs $O(n K^2 q^2)$ and step 5 costs $O(K^3 q^3)$. Subtracting the maximum in step 2 keeps $e^{\eta}$ from overflowing.

The digits test this. The 1797 handwritten digits of Chapter 1 have 64 pixels each, which we divide by 16. A shuffle with seed 20260505 puts 597 digits in the test set and 1200 in the training set. Here $K = 10$ and $q = 65$, so the system of step 5 has 650 unknowns. With $\lambda = 0.1$, Newton's method raises $\ell_\lambda$ from $-1200 \log 10 = -2763.10$ to $-85.07$ in 8 steps, with a final gradient of $3.1 \times 10^{-9}$. At the fit the log-likelihood $\ell$ itself is $-37.81$. The model makes 3 errors on the training digits and 23 on the 597 test digits, sorted in @fig:clf-digits-confusion.

::: figure fig:clf-digits-confusion {fig=c5-clf-digits-confusion width=0.95}
The confusion matrix of the multinomial logistic model ($\lambda = 0.1$) on the 597 test digits: the true digit across the rows and the predicted digit down the columns. The diagonal holds the 574 right calls, and 23 digits fall off it. The largest errors are four fives called nine and three eights called one.
:::

With $\lambda = 0.01$ the model makes no training errors, so the training digits are separated, as the tumours are. Then the unpenalized estimate does not exist, and the penalty is needed again.

::: check chk:clf-irls
1. Find the working response $z_i$ when $\eta_i = 0$ and $y_i = 1$.
2. Why can the gradient test stop IRLS on separated classes, although no maximum exists?
3. Show that $\operatorname{softmax}(\eta + c \mathbf{1}) = \operatorname{softmax}(\eta)$ for every number $c$.
:::
