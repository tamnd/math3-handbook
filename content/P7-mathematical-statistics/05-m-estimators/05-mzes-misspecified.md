---
title: When the model is wrong
---

A model is a choice of the statistician, and the law of the data need not belong to it. What does maximum likelihood estimate then, and which standard error is right?

## The nearest law of the model

A family $\{P_\theta : \theta \in \Theta\}$ is a **misspecified model** for the data if the true law $P$ is none of the $P_\theta$. Let $P$ have a density $p$, and let $P \ln p$ be finite. Then
$$ P \ln p_\theta = P \ln p - D(P \Vert P_\theta) . $$ {#eq:mzes-nearest}
So the target of maximum likelihood is the law of the model with the least [[relative-entropy|relative entropy]] from the truth. If $\theta \mapsto P \ln p_\theta$ has exactly one maximum point $\theta_0$, we call it the **pseudo-true parameter**. That such a point exists and is unique is a hypothesis on $P$ and on the model.

The theorems of the last two sections do not ask that the model is right. So under their conditions, with $m_\theta = \ln p_\theta$, the estimator converges to $\theta_0$, and
$$ \sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N \big( 0, V^{-1} S V^{-1} \big) , \quad V = - P \dot s_{\theta_0} , \quad S = P s_{\theta_0} s_{\theta_0}^{\mathsf T} . $$ {#eq:mzes-white}
Both means are under $P$, and in general $V \ne S$. The usual standard errors use $V^{-1}$ or $S^{-1}$ alone, and they are wrong in both directions: too small or too large. Halbert White made the sandwich known for linear regression [@white1980].

::: proposition prop:mzes-sandwich-consistent (A consistent estimate of the sandwich) {lean="none: Mathlib has no asymptotic theory of estimators"}
Let $\psi_\theta$ satisfy the classical conditions at $\theta_0$, and let $P \sup \{ \lvert \psi_\theta \rvert^2 : \lvert \theta - \theta_0 \rvert \le \delta \} < \infty$ for some $\delta > 0$. Let $\hat\theta_n \to \theta_0$ in probability, and let
$$ \hat V = - P_n \dot\psi_{\hat\theta_n} , \qquad \hat S = P_n \psi_{\hat\theta_n} \psi_{\hat\theta_n}^{\mathsf T} . $$ {#eq:mzes-hats}
Then $\hat V^{-1} \hat S \hat V^{-\mathsf T} \to V^{-1} S V^{-\mathsf T}$ in probability.
:::

::: proof
We use @eq:mzes-local-lln twice. For $f_\theta = \dot\psi_\theta$ the bound is $M$, and we get $\hat V \to V$. For $f_\theta = \psi_\theta \psi_\theta^{\mathsf T}$ the norm is $\lvert \psi_\theta \rvert^2$. The extra hypothesis is the bound that we need, and $\hat S \to S$. The matrix $V$ is invertible, so $\hat V$ is invertible with a chance that goes to $1$, and the product is a continuous function of $\hat V$ and $\hat S$ near $(V, S)$.
:::

Let $\hat c_j$ be the $j$-th diagonal entry of this estimate, and let its limit $c_j$ be positive. Then the interval $\hat\theta_{n,j} \pm 1.96 \sqrt{\hat c_j / n}$ contains $\theta_{0,j}$ with a chance that goes to $0.95$, whether the model is right or wrong.

::: example ex:mzes-gamma (An exponential model for gamma data)
The model says that $X$ has the density $\frac1\theta e^{-x/\theta}$ on $(0, \infty)$. In truth $X$ has a gamma law with the shape $2$ and the mean $\theta_0$, so its variance is $\theta_0^2/2$. The score is $s_\theta(x) = (x - \theta)/\theta^2$, and the estimator is $\bar X$. The target is the true mean. At $\theta_0$
$$ V = \frac{1}{\theta_0^2} , \qquad S = \frac{1}{\theta_0^4} \cdot \frac{\theta_0^2}{2} = \frac{1}{2 \theta_0^2} , \qquad V^{-1} S V^{-1} = \frac{\theta_0^2}{2} . $$
The model alone gives the variance $V^{-1} = \theta_0^2$, twice the right one. So the usual interval is too long. In the limit it contains $\theta_0$ with the chance $2 \Phi(1.96 \sqrt 2) - 1 = 0.994$. @fig:mzes-wrong-model shows the nearest law for $\theta_0 = 1$.
:::

::: figure fig:mzes-wrong-model {fig=p7-mzes-wrong-model width=0.95 panels=2}
The nearest exponential law. (a) The density of the gamma law with the shape $2$ and the mean $1$ (solid), and the density of the exponential law with the mean $1$ (dashed). (b) The relative entropy $D(P \Vert P_\theta)$ from this gamma law to the exponential law with the mean $\theta$. Its least value is $0.116$, at $\theta = 1$. No law of the model reaches $0$.
:::

## Only the mean must be right

In a generalized linear model the law of the answer $y$, given a vector $x \in \mathbb{R}^k$, belongs to an exponential family with $\eta = x^{\mathsf T} \beta$ and $T(y) = y$. Its mean is $A'(\eta)$ and its variance is $A''(\eta)$ (@thm:smod-cumulants). The score is
$$ \psi_\beta(x, y) = \big( y - A'(x^{\mathsf T} \beta) \big) \, x . $$ {#eq:mzes-glm}
Now forget the family and keep the equation. Let the pairs $(x_i, y_i)$ be independent with one law. Suppose only that the conditional mean is right, $E(y \mid x) = A'(x^{\mathsf T} \beta_0)$ for some $\beta_0$. Then $P \psi_{\beta_0} = 0$. Under the classical conditions the zeros near $\beta_0$ have a normal limit law with the sandwich of
$$ V = E \, A''(x^{\mathsf T} \beta_0) \, x x^{\mathsf T} , \qquad S = E \operatorname{Var}(y \mid x) \, x x^{\mathsf T} . $$ {#eq:mzes-glm-matrices}
The two matrices are equal if the variance of the model is right too. For Poisson regression $A(\eta) = e^\eta$, so the model claims that the variance equals the mean. Counts often vary more. The estimate stays consistent, but the usual standard error is too small.

::: example ex:mzes-breaks (Breaks of a warp thread)
On $18$ looms with a low tension and $18$ looms with a high tension the breaks of the warp thread were counted [@tippett1950]. The means are $36.39$ and $21.67$, and the variances are $270.5$ and $69.8$. These are far above the means. Let $x = (1, z)$ with $z = 0$ for low and $z = 1$ for high tension. The second coefficient of the Poisson regression is $\hat\beta_2 = \ln \frac{21.67}{36.39} = -0.518$, so the ratio of the means is $0.596$. The usual standard error is $0.064$, and the sandwich gives $0.136$. With the sandwich the interval for the ratio of the means is $e^{-0.518 \pm 1.96 \cdot 0.136}$, about $(0.456, 0.778)$.
:::

The theorem needs independent terms. If the data come in groups, for example several visits of one patient, then one group is one observation. Let $n$ be the number of groups, and let $\psi_\beta$ be the sum of @eq:mzes-glm over the members of the group. If the mean of each member is right, then still $P \psi_{\beta_0} = 0$. The matrix $S$ is now the covariance matrix of a sum, so it contains all covariances inside a group, and nobody has to model them. The number of groups must be large. The number of data in a group does not help the limit theorem.

::: check chk:mzes-misspecified
1. Data from $N(\mu, 4)$ are fitted with the model $N(\theta, 1)$. Find $V$, $S$ and the sandwich.
2. Which of the two standard errors in @ex:mzes-breaks would be right if the counts were Poisson variables?
3. A study has $3$ schools with $400$ pupils each. Why is the sandwich with schools as groups not reliable?
:::
