---
title: The logistic regression model
---

Under Gaussian classes with a common covariance, the log odds @eq:clf-lda-odds are an affine function of $x$. The second way to estimate the Bayes classifier takes this as the model, and fits it with no model for the densities $f_k$.

## The model

We have $n$ pairs $(x_i, y_i)$ with $y_i \in \{0, 1\}$. We put a first coordinate 1 in front of each measurement vector, so that $x_i \in \mathbb{R}^q$ with $q = p + 1$, and the first coefficient is an intercept. Let $X$ be the $n \times q$ matrix with rows $x_i^T$, and let $\sigma(t) = 1 / (1 + e^{-t})$ be the [[logistic-function|logistic function]].

::: definition def:clf-logistic-model (Logistic regression model)
The **logistic regression model** says that $Y_1, \dots, Y_n$ are independent, with
$$ P(Y_i = 1) = p_i = \sigma(x_i^T \beta) , \quad \text{that is} \quad \log \frac{p_i}{1 - p_i} = x_i^T \beta , $$
for a coefficient vector $\beta \in \mathbb{R}^q$. The fitted classifier calls $x$ class 1 when $\sigma(x^T \hat\beta) > 1/2$, that is when $x^T \hat\beta > 0$.
:::

::: lean def:clf-logistic-model
:::

A coefficient $\beta_j$ is the change in the log odds when $x_j$ grows by one unit. So $e^{\beta_j}$ is the factor by which the odds change.

With $\eta_i = x_i^T \beta$, the log-likelihood is
$$ \ell(\beta) = \sum_{i=1}^n \big( y_i \log p_i + (1 - y_i) \log (1 - p_i) \big) = \sum_{i=1}^n \big( y_i \eta_i - \log (1 + e^{\eta_i}) \big) . $$ {#eq:clf-loglik}
Put $s_i = 2 y_i - 1 \in \{-1, 1\}$. Each term equals $-\log (1 + e^{-s_i \eta_i})$, so $-\ell$ is the sum of the [[logistic-loss|logistic loss]] of C4 (@def:sgd-logistic-loss) at the margins $s_i \eta_i$. C4 minimized it by stochastic gradients; here we maximize $\ell$ by Newton's method.

::: proposition prop:clf-concave (The log-likelihood is concave)
Let $p = (p_1, \dots, p_n)$ and $W = \operatorname{diag}(p_i (1 - p_i))$. The gradient and the Hessian of $\ell$ are
$$ \nabla \ell(\beta) = X^T (y - p) , \qquad \nabla^2 \ell(\beta) = -X^T W X . $$ {#eq:clf-gradient}
Hence $\ell$ is concave, and strictly concave when $X$ has full column rank.
:::

::: proof
Since $\sigma' = \sigma (1 - \sigma)$, the term $y_i \eta - \log (1 + e^{\eta})$ has the derivative $y_i - \sigma(\eta)$ and the second derivative $-\sigma(\eta)(1 - \sigma(\eta))$ in $\eta$. With $\eta_i = x_i^T \beta$, the chain rule gives the gradient $\sum_i (y_i - p_i) x_i$ and the Hessian $-\sum_i p_i (1 - p_i) x_i x_i^T$. For $v \in \mathbb{R}^q$,
$$ v^T X^T W X v = \sum_{i=1}^n p_i (1 - p_i) (x_i^T v)^2 \ge 0 . $$
Each weight is positive. If $X$ has full column rank and $v \ne 0$, then $X v \ne 0$ and the sum is positive. The [[hessian-matrix|Hessian]] test (@prop:cvxf-hessian-test) applied to $-\ell$ gives the claims.
:::

::: lean prop:clf-concave
:::

The Hessian does not depend on $y$. That fact makes Newton's method and Fisher scoring the same method in @sec:clf-irls.

## When the estimate exists

A concave function need not attain its supremum. Here the failure has a clear cause in the data.

::: theorem thm:clf-logistic-existence (Albert and Anderson)
Let $X$ have full column rank. Call the classes separated if there is a $b \ne 0$ with
$$ x_i^T b \ge 0 \text{ for every } y_i = 1 \quad \text{and} \quad x_i^T b \le 0 \text{ for every } y_i = 0 . $$
The separation is complete if all these inequalities are strict, and quasi-complete otherwise. The maximum likelihood estimate $\hat\beta$ exists exactly when the classes are not separated, and then it is unique.
:::

::: proof
Each term of @eq:clf-loglik, $-\log (1 + e^{-s_i \eta_i})$, increases with $s_i \eta_i$. Suppose the classes are separated by $b$. Then $s_i x_i^T b \ge 0$ for all $i$, so $t \mapsto \ell(\beta + t b)$ does not decrease on $t \ge 0$, for every $\beta$. If $\beta$ were a maximizer, then $\ell(\beta + t b) = \ell(\beta)$ for all $t \in [0, 1]$. This contradicts the strict concavity of @prop:clf-concave, since $b \ne 0$.

Suppose the classes are not separated. For a unit vector $b$, let $g(b) = \max_i (-s_i x_i^T b)$. Then $g(b) > 0$ for every unit $b$: if $g(b) \le 0$, then $b$ would separate the classes. As $g$ is continuous on the compact unit sphere, $g(b) \ge m > 0$ there. Write $\beta = r b$ with $r = |\beta|$ and $|b| = 1$. Some $i$ has $s_i \eta_i \le -r m$, so its term is at most $-\log (1 + e^{r m}) < -r m$. All the other terms are negative, hence $\ell(\beta) < -r m$. So the set $\{\beta : \ell(\beta) \ge \ell(0)\}$ lies in the ball of radius $-\ell(0) / m = n \log 2 / m$. That set is closed and bounded, so the continuous $\ell$ has a maximizer on it, and this maximizer is a maximizer on $\mathbb{R}^q$. It is unique since $\ell$ is strictly concave.
:::

::: lean thm:clf-logistic-existence
:::

Under separation, $\ell(\beta + t b)$ tends to its supremum as $t \to \infty$. Under complete separation that supremum is 0, the value of a model that gives every point its own class with probability 1.

In @fig:clf-separation the direction $b = (-2, 1, 1)$ has $x_1 + x_2 - 2$ at most $-0.46$ on class 0 and at least $0.93$ on class 1. Along it, $\ell(t b)$ is $-27.73$, $-6.40$, $-1.86$, $-0.31$ and $-0.028$ at $t = 0, 1, 2, 4, 8$. No finite $\beta$ is best.

::: figure fig:clf-separation {fig=c5-clf-separation width=0.95}
Left: two simulated classes of 20 points each (seed 20260503), normal with covariance $0.25 I$ and means $(0, 0)$ (filled) and $(2, 2)$ (hollow). The line $x_1 + x_2 = 2$ separates them completely. Right: the log-likelihood $\ell(t b)$ with $b = (-2, 1, 1)$ rises from $-27.73$ at $t = 0$ towards 0 and never attains it.
:::

The tumours give a real case. With all 30 measurements, the iterates of @sec:clf-irls classify all 400 training tumours correctly, so they separate the classes completely. By @thm:clf-logistic-existence, the maximum likelihood estimate does not exist for the 30 measurements. Thirty numbers per tumour give enough room to pass a hyperplane between 153 malignant and 247 benign points.

## The tumour fit

With the 10 mean measurements, standardized as in @sec:clf-opening, the classes are not separated and the estimate exists. The largest coefficients are 12.95 for the area, $-11.76$ for the radius and 5.36 for the perimeter. These three measure the size of the same nucleus, and they are close to collinear. Their large coefficients of opposite sign mostly cancel, and none of them has a meaning by itself. The coefficient 1.61 of the texture is easier to read: one standard deviation more texture, with the other measurements fixed, multiplies the odds of malignancy by $e^{1.61} \approx 5.0$. The intercept is 0.96 and the coefficient of the concave points is 2.03.

The fitted classifier makes 12 errors on the 169 test tumours and 24 on the 400 training tumours. In @fig:clf-logistic most tumours lie far from $\eta = 0$, where the probability is close to 0 or 1. The errors fall in the band where the curve rises.

::: figure fig:clf-logistic {fig=c5-clf-logistic width=0.95}
The fitted probability $\sigma(\eta)$ of malignancy against the linear predictor $\eta = x^T \hat\beta$ of the 10 mean measurements. The ticks are the 169 test tumours, malignant at the top and benign at the bottom; 14 malignant tumours with $\eta > 15$ lie beyond the right edge. The rule $\eta > 0$ calls 9 benign tumours malignant and 3 malignant tumours benign.
:::

::: check chk:clf-logistic
1. If $p = 0.8$, what are the odds and the log odds?
2. Why does the Hessian $-X^T W X$ not depend on the classes $y_i$?
3. Three points on a line, at $x = 1, 2, 3$, have the classes 0, 1, 0. With an intercept, does the maximum likelihood estimate exist?
:::
