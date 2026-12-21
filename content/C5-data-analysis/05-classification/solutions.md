---
title: Solutions
---

## Check yourself

::: answer chk:clf-opening
1. It makes 37 errors on 400 training tumours, so it is right on $363 / 400 = 0.9075$ of them. On the test set it is right on $156 / 169 = 0.923$.
2. It calls every malignant tumour benign, so it makes 59 errors, a rate of 0.349.
3. A threshold chosen on the test set fits the test set. Its test error is then a training error and is optimistic for new tumours.
:::

::: answer chk:clf-bayes
1. At $x = 1.4236$ the two terms $\pi_k f_k(x)$ are equal, so $p(x) = 1/2$. At $x = 0$, $p(0) = 0.3 e^{-2} / (0.7 + 0.3 e^{-2}) = 0.0548$.
2. The $p_k(x)$ have the sum 1, so the largest is at least $1/K$. Hence $R^* = 1 - E[\max_k p_k(X)] \le 1 - 1/K$.
3. With $c_0 = 3 c_1$, the threshold is $c_0 / (c_0 + c_1) = 3/4$.
:::

::: answer chk:clf-lda
1. Each pair of classes ties on a line. In general the boundaries are three half-lines from one point. If the three means lie on a line, the boundaries are at most two parallel lines (one if the middle class is never the most probable).
2. Two means give 20 numbers, two covariance matrices give $2 \cdot 55 = 110$, and one prior gives 1: 131 in all. LDA needs $20 + 55 + 1 = 76$.
3. Both $w^T B w$ and $w^T S_W w$ are multiplied by $c^2$. So only the direction of $w_1$ is fixed, and its length is a choice, such as $w_1^T S_W w_1 = 1$.
:::

::: answer chk:clf-logistic
1. The odds are $0.8 / 0.2 = 4$ and the log odds $\log 4 = 1.386$.
2. The classes enter $\ell$ only through the terms $y_i \eta_i$, which are linear in $\beta$. Their second derivatives are 0.
3. Yes. The matrix with rows $(1, 1)$, $(1, 2)$, $(1, 3)$ has full column rank. A separating $b$ would satisfy $b_0 + b_1 \le 0$, $b_0 + 2 b_1 \ge 0$ and $b_0 + 3 b_1 \le 0$. The first and third give $b_0 + 2 b_1 \le 0$, so $b_0 + 2 b_1 = 0$. Then $b_0 + b_1 = -b_1 \le 0$ and $b_0 + 3 b_1 = b_1 \le 0$, so $b_1 = 0$ and $b_0 = 0$. No $b \ne 0$ separates, and @thm:clf-logistic-existence applies.
:::

::: answer chk:clf-irls
1. $p_i = 1/2$ and $w_i = 1/4$, so $z_i = 0 + (1 - 1/2) / (1/4) = 2$.
2. Along a separating direction every $p_i$ tends to $y_i$, so the gradient $X^T (y - p)$ tends to 0 while $|\beta|$ grows. The test sees a small gradient far from any maximum, since none exists.
3. Multiply the numerator and the denominator of each entry by $e^{-c}$.
:::

::: answer chk:clf-knn
1. Each training point has distance 0 from itself and a positive distance from the other points. So it is its own nearest neighbour and gets its own class.
2. Every point gets the majority class of the training set, with a tie broken by the class of the nearest point.
3. Between $0.05$ and $2 \cdot 0.05 \cdot 0.95 = 0.095$.
:::

::: answer chk:clf-roc
1. The curve goes from $(0, 0)$ up to $(0, 1)$ and across to $(1, 1)$, and the AUC is 1.
2. The function $e^s$ is increasing, so $e^{s_i} > e^c$ exactly when $s_i > c$, and the order and the ties of the scores do not change. The points $(F, T)$ are the same.
3. Every point is called positive. The sensitivity is 1 and the specificity is 0.
:::

## Exercises

::: solution exr:clf-bayes-1d
With equal priors, class 1 wins when $f_1(x) > f_0(x)$, that is $(x - b)^2 < (x - a)^2$, that is $x > m = (a + b)/2$. A class 0 point errs when it exceeds $m$, with probability $1 - \Phi((m - a)/s) = \Phi(-(b - a)/(2 s))$. A class 1 point errs when it is below $m$, with the same probability. With weights $1/2$ each, $R^* = \Phi(-(b - a)/(2 s))$.
:::

::: solution exr:clf-logit
The logits are $\log (1/9) = -2.197$, $0$ and $\log 99 = 4.595$. With $t = \log (p / (1 - p))$, $\sigma(t) = 1 / (1 + (1 - p)/p) = p$. Last, $1 - \sigma(t) = e^{-t} / (1 + e^{-t}) = 1 / (e^t + 1) = \sigma(-t)$.
:::

::: solution exr:clf-sens-spec
The sensitivity is $56 / 59 = 0.949$, the specificity $100 / 110 = 0.909$, and the error rate $13 / 169 = 0.077$. A patient with a benign tumour cares about the specificity: 10 of 110 such patients get a false alarm.
:::

::: hint exr:clf-penguins-two
There are 151 Adelie and 68 Chinstrap penguins with both bill measurements. Standardize the two measurements first. If IRLS does not settle, test the two classes for separation by @thm:clf-logistic-existence.
:::

::: solution exr:clf-cost-matrix
As in the proof of @thm:clf-bayes-optimal, the expected cost of $g$ is $\int \sum_k C_{k g(x)} \, p_k(x) f(x) \, dx$. At each $x$ the integrand is least when $g(x)$ minimizes $\sum_k C_{kl} \, p_k(x)$ over $l$. For $K = 2$, put $c_0 = C_{01}$ and $c_1 = C_{10}$. Calling class 1 costs $c_0 (1 - p(x))$ and calling class 0 costs $c_1 p(x)$, so class 1 wins when $p(x) > c_0 / (c_0 + c_1)$.
:::

::: solution exr:clf-concave
The log-likelihood depends on $\beta$ only through $X \beta$. If $X v = 0$ for some $v \ne 0$, then $\ell(\beta + t v) = \ell(\beta)$ for all $t$, so $\ell$ is constant on a line and not strictly concave. Each term of @eq:clf-loglik is strictly concave in $\eta_i$, so $\eta \mapsto \ell$ is strictly concave in $\eta = X \beta$. If $\hat\beta$ is a maximizer, every maximizer has the same $X \beta = X \hat\beta$, and the maximizers are the set $\hat\beta + \ker X$.
:::

::: solution exr:clf-softmax-hessian
The term of point $i$ is $\ell_i = \eta_{i y_i} - \log \sum_l e^{\eta_{il}}$. Its derivative in $\eta_{ik}$ is $\mathbf{1}\{y_i = k\} - p_{ik}$, and $\partial p_{ik} / \partial \eta_{il} = p_{ik} (\delta_{kl} - p_{il})$. Since $\partial \eta_{ik} / \partial \beta_k = x_i$, the chain rule gives the gradient and the blocks. For $v = (v_1, \dots, v_K)$ put $a_k = x_i^T v_k$. Point $i$ adds to $-v^T \nabla^2 \ell \, v$ the amount
$$ \sum_{k, l} a_k \, p_{ik} (\delta_{kl} - p_{il}) \, a_l = \sum_k p_{ik} a_k^2 - \Big( \sum_k p_{ik} a_k \Big)^2 , $$
the variance of $a_Y$ when $P(Y = k) = p_{ik}$. It is at least 0. In matrix form, $\operatorname{diag}(p) - p p^T = E[e_Y e_Y^T] - E[e_Y] E[e_Y]^T$, the covariance matrix of $e_Y$.
:::

::: solution exr:clf-first-step-midpoint
The least squares intercept is $a = \bar r - \gamma^T \bar x$. Here $\bar r = 4 n_1 / n - 2 = 0$ and $\bar x = (\hat\mu_0 + \hat\mu_1) / 2$. So the first step calls class 1 when $\gamma^T \big( x - \frac12 (\hat\mu_0 + \hat\mu_1) \big) > 0$. By @prop:clf-first-step and $S_W = (n - 2) \hat\Sigma$, the slopes are $\gamma = c' \hat\Sigma^{-1} d$ with $c' > 0$. So the rule is $w^T x - \frac12 (\hat\mu_1 + \hat\mu_0)^T w > 0$ with $w = \hat\Sigma^{-1} d$. This is the LDA rule of @eq:clf-lda-odds, whose term $\log (\hat\pi_1 / \hat\pi_0)$ is 0 for equal sizes.
:::

::: solution exr:clf-auc-small
In falling order the groups are 0.9 (positive), 0.8 (positive), 0.7 (negative), 0.6 (two positives and one negative), 0.3 (positive), 0.2 and 0.1 (negatives), with $n_1 = 5$ and $n_0 = 4$. The curve goes up to $(0, 0.4)$, across to $(0.25, 0.4)$, diagonally to $(0.5, 0.8)$, up to $(0.5, 1)$ and across to $(1, 1)$. The areas are $0.1 + 0.15 + 0.25 + 0.25 = 0.75$. By pairs, the positives beat $4, 4, 2.5, 2.5, 2$ negatives, with the sum 15, and $15 / 20 = 0.75$.
:::

::: hint exr:clf-digits-k
The 1-NN, 3-NN and 5-NN errors are 7, 9 and 9. Many pixels on the border are almost always 0. Standardizing divides them by a small standard deviation, and a little noise there then counts as much as the strokes of the digit.
:::

::: hint exr:clf-ridge-path
For $\lambda = 0.1$, 1 and 10, IRLS takes 11, 9 and 8 steps, and each fit makes 2 test errors. As $\lambda$ falls towards 0, $|\beta|$ grows without bound, since the classes are separated.
:::

::: solution exr:clf-lean-sigmoid
Mathlib has the identity as `Real.sigmoid_neg`.

```lean
import Mathlib.Analysis.SpecialFunctions.Sigmoid

theorem clf_sigmoid_neg (x : ℝ) : Real.sigmoid (-x) = 1 - Real.sigmoid x :=
  Real.sigmoid_neg x
```
:::

::: hint exr:clf-tumour-four
With the 10 means the test errors are 9, 10, 12 and 12. With all 30 measurements LDA makes 7, QDA 8 and the penalized logistic model 2.
:::

::: solution exr:clf-excess-risk
By the proof of @thm:clf-bayes-optimal, $1 - R(g) = E[p_{g(X)}(X)]$, so $R(g) - R^* = E[p_{g^*(X)}(X) - p_{g(X)}(X)]$. Where $g = g^*$ the difference is 0. Where they differ it is $\max(p, 1 - p) - \min(p, 1 - p) = |2 p - 1|$. For the second claim, suppose $g(x) \ne g^*(x)$. Then $p(x)$ and $\hat p(x)$ lie on opposite sides of $1/2$, or one of them equals it, so $|2 p - 1| = 2 |p - \tfrac12| \le 2 |p - \hat p|$.
:::

::: solution exr:clf-fisher-nearest-mean
With $w_j = L^{-T} v_j$ we have $w_j^T S_W w_j = v_j^T v_j = 1$, and $\sum_j w_j w_j^T = L^{-T} \big( \sum_j v_j v_j^T \big) L^{-1} = L^{-T} L^{-1} = S_W^{-1}$. If $\lambda_j = 0$, then $0 = w_j^T B w_j = \sum_k n_k (w_j^T (\hat\mu_k - \bar x))^2$, so $w_j^T \hat\mu_k = w_j^T \bar x$ for all $k$. With equal priors LDA minimizes
$$ (x - \hat\mu_k)^T \hat\Sigma^{-1} (x - \hat\mu_k) = (n - K) \sum_j \big( w_j^T x - w_j^T \hat\mu_k \big)^2 . $$
The terms with $\lambda_j = 0$ do not depend on $k$. At most $K - 1$ eigenvalues are positive, so the first $K - 1$ coordinates decide.
:::

::: solution exr:clf-separation-limits
The design rows are $(1, -1)$, $(1, 0)$, $(1, 0)$, $(1, 1)$. The vector $b = (0, 1)$ gives $x_i^T b = -1, 0$ on class 0 and $0, 1$ on class 1, so it separates, with equality at the two points $x = 0$. The two points at $x = 0$ have the same $\eta = \beta_0$, one in each class, so their terms sum to $\log \sigma(\beta_0) + \log (1 - \sigma(\beta_0)) \le -2 \log 2$. Hence $\ell \le -2 \log 2$. Along $\beta = (0, t)$ the other two terms tend to 0 and the sum tends to $-2 \log 2$. No maximizer exists by @thm:clf-logistic-existence. No $b$ separates completely: the two points $x = 0$ need $b_0 < 0$ for class 0 and $b_0 > 0$ for class 1. Under complete separation by $b$, each term $-\log (1 + e^{-t s_i x_i^T b})$ tends to 0 as $t \to \infty$, and $\ell < 0$ always, so $\sup \ell = 0$.
:::

::: solution exr:clf-auc-ranks
The rank of a score is the number of smaller scores plus $(t + 1)/2$, where $t$ counts the scores equal to it, itself included. For a positive $i$, split these counts into negatives and positives. The negatives give $N_i = \#\{\text{negatives below}\} + \frac12 \#\{\text{negatives tied}\}$, and the sum of the $N_i$ is the pair count $n_0 n_1 \cdot \mathrm{AUC}$ of @eq:clf-auc. The positives give the rank of $i$ within the positives only, and these ranks have the sum $n_1 (n_1 + 1)/2$.
:::

::: solution exr:clf-cover-hart
Let $m = \min(p, 1 - p) \le 1/2$, so that $R^* = E[m]$ and $2 p (1 - p) = 2 m (1 - m)$. Since $1 - m \ge 1/2$, $2 m (1 - m) \ge m$, which gives $R^* \le R_{\mathrm{NN}}$. The function $m \mapsto 2 m (1 - m)$ is concave, so Jensen's inequality gives $E[2 m (1 - m)] \le 2 E[m] (1 - E[m])$. For $K$ classes let $r = 1 - \max_k p_k$, so $R^* = E[r]$. The other $K - 1$ posteriors have the sum $r$, so their squares have a sum of at least $r^2 / (K - 1)$ by Cauchy and Schwarz. Then $1 - \sum_k p_k^2 \le 1 - (1 - r)^2 - r^2 / (K - 1) = 2 r - K r^2 / (K - 1)$. This is concave in $r$, and Jensen's inequality gives $R_{\mathrm{NN}} \le R^* (2 - K R^* / (K - 1))$.
:::

::: solution exr:clf-albert-anderson
Let the columns of an $n \times r$ matrix $X_1$ be a basis of the column space of $X$. Each $X \beta$ equals $X_1 \gamma$ for one $\gamma$, and $\ell(\beta)$ depends only on $\gamma$. A $b$ with $X b \ne 0$ separates exactly when $\gamma \ne 0$ with $X_1 \gamma = X b$ separates for $X_1$. Since $X_1$ has full column rank, @thm:clf-logistic-existence applies to it. It gives a maximizer $\hat\gamma$ exactly when no such $b$ exists, and $\hat\gamma$ is unique. The maximizers of $\ell$ are then the $\beta$ with $X \beta = X_1 \hat\gamma$, the set $\hat\beta + \ker X$.
:::
