---
title: Gaussian conditioning and the Kalman filter
---

For Gaussian vectors every conditional expectation is an affine function, and every conditional law is Gaussian. So a few means and variances carry all the information. Start with a sample.

## A binned sample

The Go function `BinnedRegression` draws $100\,000$ pairs $(X, Y)$ of standard normal variables with the correlation $\rho = 0.8$, with seed $2$. It sorts them by $Y$ into the bins $[-2.5, -2), [-2, -1.5), \ldots, [2, 2.5)$, and averages $X$ in each bin. Here are six of the ten bins:

| bin of $Y$ | $[-2.5, -2)$ | $[-1.5, -1)$ | $[-0.5, 0)$ | $[0, 0.5)$ | $[1, 1.5)$ | $[2, 2.5)$ |
| --- | --- | --- | --- | --- | --- | --- |
| mean of $Y$ | $-2.2145$ | $-1.2248$ | $-0.2456$ | $0.2470$ | $1.2226$ | $2.2049$ |
| mean of $X$ | $-1.7659$ | $-0.9813$ | $-0.1968$ | $0.1943$ | $0.9680$ | $1.7775$ |
| $0.8 \times$ mean of $Y$ | $-1.7716$ | $-0.9799$ | $-0.1965$ | $0.1976$ | $0.9781$ | $1.7639$ |

The averages follow the line $x = 0.8 y$. P1 found this line for a bivariate normal density (@fig:ce-bvn-regression). @fig:cexp-gaussian adds that the spread of $X$ in a narrow bin does not depend on the bin.

::: figure fig:cexp-gaussian {fig=p3-cexp-gaussian width=1.0 panels=2}
A Gaussian pair with $\rho = 0.8$. (a) $1000$ points $(Y, X)$, the averages of $X$ in the bins of $Y$ (large dots), and the line $x = 0.8 y$. (b) A histogram of $X$ for the points of $100\,000$ with $0.95 \le Y < 1.05$, and the normal density with the mean $0.8$ and the variance $0.36$.
:::

## The theorem

Let $(X, Y)$ be a Gaussian vector in $\mathbb{R}^{1 + m}$ (@def:lind-gaussian-vector), with $X$ real and $Y = (Y_1, \ldots, Y_m)$. Write $\mu_X$ and $\mu_Y$ for the means, $\Sigma_{YY}$ for the covariance matrix of $Y$, and $c \in \mathbb{R}^m$ for the vector with the entries $c_j = \operatorname{Cov}(X, Y_j)$.

::: proposition prop:cexp-gaussian (Conditioning a Gaussian vector)
Let $\Sigma_{YY}$ be invertible, let $a = \Sigma_{YY}^{-1} c$, and let $v = \operatorname{Var} X - \langle a, c \rangle$. Then

1. $\mathbb{E}[X \mid Y] = \mu_X + \langle a, Y - \mu_Y \rangle$;
2. the law $N\big(\mu_X + \langle a, y - \mu_Y \rangle, v\big)$ is a regular conditional law of $X$ given $Y = y$.

Moreover the error $W = X - \mathbb{E}[X \mid Y]$ is independent of $Y$, with the law $N(0, v)$.
:::

::: proof
Let $W = X - \mu_X - \langle a, Y - \mu_Y \rangle$. The vector $(W, Y)$ is an affine image of $(X, Y)$, so it is Gaussian by @prop:lind-gaussian-linear. Its mean is $(0, \mu_Y)$, and $\operatorname{Cov}(W, Y_j) = c_j - (\Sigma_{YY} a)_j = 0$. By @prop:lind-uncorrelated-independent, $W$ is independent of $Y$. Its variance is $\operatorname{Var} X - 2 \langle a, c \rangle + \langle a, \Sigma_{YY} a \rangle = \operatorname{Var} X - \langle a, c \rangle = v$.

1. Write $X = W + h(Y)$ with $h(y) = \mu_X + \langle a, y - \mu_Y \rangle$. By @prop:cexp-independent, $\mathbb{E}[W \mid Y] = 0$, and $\mathbb{E}[h(Y) \mid Y] = h(Y)$.

2. For Borel sets $A$ and $B$, the product law of $(W, Y)$ (@prop:indep-product-law) and Tonelli's theorem give
$$ \mathbb{P}(X \in B, Y \in A) = \int_A \mathbb{P}\big(W + h(y) \in B\big) \, \mathbb{P}_Y(dy) . $$
The law of $W + h(y)$ is $N(h(y), v)$, so this is @eq:cexp-regular.
:::

::: lean prop:cexp-gaussian
:::

For $m = 1$ and standard variables with the correlation $\rho$, we get $a = \rho$ and $v = 1 - \rho^2$. For $\rho = 0.8$ this is the line of the table and the variance $0.36$ of @fig:cexp-gaussian. The conditional variance $v$ does not depend on $y$, and it is smaller than $\operatorname{Var} X$ unless $c = 0$. A Gaussian measurement always helps, and by the same amount whatever it shows.

Part 1 shows more. Since $\mathbb{E}[X \mid Y]$ is affine in $Y$, the projection of @thm:cexp-l2-projection on all of $L^2(\sigma(Y))$ is the same as the projection on the space of dimension $m + 1$ spanned by $1, Y_1, \ldots, Y_m$. For Gaussian vectors the best guess is the best affine guess, and linear algebra computes it.

## The Kalman filter

A hidden quantity moves at random, and we measure it with noise at each step:
$$ X_k = X_{k-1} + W_k , \qquad Y_k = X_k + V_k , \qquad k = 1, 2, \ldots $$
Here $X_0 \sim N(m_0, p_0)$, $W_k \sim N(0, q)$ and $V_k \sim N(0, r)$, with $q, r > 0$, all independent. Let $\mathcal{Y}_k = \sigma(Y_1, \ldots, Y_k)$, with $\mathcal{Y}_0 = \{\emptyset, \Omega\}$. Every finite family of the $X_j$ and $Y_j$ is an affine image of independent normal variables, so it is a Gaussian vector. The aim is the conditional law of $X_k$ given $\mathcal{Y}_k$. By @prop:cexp-gaussian it is $N(m_k, p_k)$ with $m_k = \mathbb{E}[X_k \mid \mathcal{Y}_k]$ and a number $p_k$.

::: proposition prop:cexp-kalman (The Kalman recursion) {lean="none: this library has not defined the model of a hidden walk with independent Gaussian noises yet, so it does not derive the recursion from the conditioning of a Gaussian vector"}
Put $p_k^- = p_{k-1} + q$ and $g_k = p_k^-/(p_k^- + r)$. Then
$$ m_k = m_{k-1} + g_k (Y_k - m_{k-1}) , \qquad p_k = (1 - g_k) \, p_k^- . $$ {#eq:cexp-kalman}
:::

::: proof
Suppose that $X_{k-1} - m_{k-1}$ has the mean $0$, the variance $p_{k-1}$, and is independent of $\mathcal{Y}_{k-1}$. This holds for $k = 1$. The last step of this proof shows that $X_k - m_k$ has the same three properties, with the variance $p_k$, so the induction goes on.

The error $e = X_k - m_{k-1} = (X_{k-1} - m_{k-1}) + W_k$ has the mean $0$ and the variance $p_k^-$. It is uncorrelated with $Y_1, \ldots, Y_{k-1}$, since both terms are independent of them. The innovation $I = Y_k - m_{k-1} = e + V_k$ is uncorrelated with them too, and $\operatorname{Var} I = p_k^- + r$ and $\operatorname{Cov}(e, I) = p_k^-$.

Let $Z = m_{k-1} + g_k I$, which is $\mathcal{Y}_k$-measurable. Then $X_k - Z = e - g_k I$ has the mean $0$, it is uncorrelated with $Y_1, \ldots, Y_{k-1}$, and
$$ \operatorname{Cov}(e - g_k I, I) = p_k^- - g_k (p_k^- + r) = 0 . $$
Since $Y_k = I + m_{k-1}$ and $m_{k-1}$ is an affine function of $Y_1, \ldots, Y_{k-1}$, it is also uncorrelated with $Y_k$. The vector $(X_k - Z, Y_1, \ldots, Y_k)$ is Gaussian, so $X_k - Z$ is independent of $\mathcal{Y}_k$ (@prop:lind-uncorrelated-independent). By @prop:cexp-independent, $\mathbb{E}[X_k - Z \mid \mathcal{Y}_k] = 0$, so $m_k = Z$. Finally $p_k = \operatorname{Var}(e - g_k I) = p_k^- - 2 g_k p_k^- + g_k^2 (p_k^- + r) = (1 - g_k) p_k^-$.
:::

The step has two halves. The prediction adds the variance $q$ of the move. The update moves the estimate towards the measurement by the fraction $g_k$, the gain, which is large when the prediction is uncertain and the measurement is precise. This is the sensor of P1, Section 8.5, applied once per step. @alg:cexp-kalman runs the recursion.

::: algorithm alg:cexp-kalman (The Kalman filter in one dimension) {lean="none: checked by the Go tests"}
```go file=examples/P3/condexp/condexp.go region=kalman
// Kalman runs the Kalman filter for the hidden walk X_k = X_{k-1} + W_k and
// the observations Y_k = X_k + V_k, with W_k ~ N(0, q), V_k ~ N(0, r) and
// X_0 ~ N(m0, p0), all independent. It returns the means m_k = E[X_k | Y_1,
// ..., Y_k] and the variances p_k of the conditional laws, for k = 1, ..., n.
func Kalman(y []float64, q, r, m0, p0 float64) (m, p []float64) {
    m = make([]float64, len(y))
    p = make([]float64, len(y))
    mean, v := m0, p0
    for k, obs := range y {
        v += q                   // predict: the law of X_k given Y_1, ..., Y_{k-1}
        g := v / (v + r)         // the gain
        mean += g * (obs - mean) // update with Y_k
        v *= 1 - g
        m[k], p[k] = mean, v
    }
    return m, p
}
```
:::

The tests check the recursion against a direct computation. For $q = 1$, $r = 4$, $m_0 = 0$, $p_0 = 1$ and the measurements $Y_1 = 1.3$, $Y_2 = -0.4$, @eq:cexp-kalman gives $m_1 = 0.433333$, $p_1 = \frac43$, and $m_2 = 0.126316$, $p_2 = \frac{28}{19} = 1.473684$. The same numbers come from @prop:cexp-gaussian for the vector $(X_2, Y_1, Y_2)$, without the recursion.

The variances $p_k$ do not depend on the measurements. They converge to the fixed point of $p \mapsto (p + q) r/(p + q + r)$, the positive root of $p^2 + qp - qr = 0$. For $q = 1$ and $r = 4$ it is $p_\infty = 1.5616$, with the gain $0.3904$. @fig:cexp-kalman shows a run. With seed $3$, $200$ steps and the start $X_0 = 0$, that is $m_0 = p_0 = 0$, the root mean square error of the raw measurements is $1.9462$, near $\sqrt{r} = 2$, and that of the filter is $1.3186$, near $\sqrt{p_\infty} = 1.2496$.

::: figure fig:cexp-kalman {fig=p3-cexp-kalman width=1.0 panels=2}
The Kalman filter for $q = 1$ and $r = 4$. (a) A hidden walk $X_k$ (thin line), the measurements $Y_k$ (dots), and the estimate $m_k$ with the band $m_k \pm 2\sqrt{p_k}$. (b) The variance $p_k$ against $k$ from $p_0 = 0$ and from $p_0 = 10$. Both approach $p_\infty = 1.5616$ (dashed).
:::

::: check chk:cexp-gaussian
1. Let $(X, Y)$ be Gaussian with $\operatorname{Var} X = 4$, $\operatorname{Var} Y = 1$, $\operatorname{Cov}(X, Y) = 1$ and the means $0$. Find $\mathbb{E}[X \mid Y]$ and the conditional variance.
2. In the Kalman filter, what are the limits of $g_k$ and $m_k$ as $r \to 0$?
3. Show that $p_k \le r$ for each $k \ge 1$.
:::
