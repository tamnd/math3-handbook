---
title: Beyond finitely many parameters
---

Suppose that we know nothing about the law of the data except that its variance is finite. Is the sample mean still the best estimator of the mean? There is no parameter $\theta$ and no score. But through the true law there are many small models with one parameter, and each of them gives a bound.

## Curves of laws

Let $P$ be a law on $\mathbb{R}$ with the mean $\mu_P$ and the variance $\sigma^2 \in (0, \infty)$. Let $g$ be a bounded Borel function with $\int g \, dP = 0$ that is not $0$ almost everywhere. For small $\lvert t \rvert$
$$ dP_{t,g} = (1 + t g) \, dP $$ {#eq:cvlm-tilt}
is a probability measure. This is a model with one real parameter $t$, and $P_{0,g} = P$. The function $g$ says where the law gets more mass and where it gets less. For $\lvert t g \rvert \le \frac12$ we have $\lvert \sqrt{1 + tg} - 1 - \frac12 t g \rvert \le t^2 g^2$. So the model is differentiable in quadratic mean at $t = 0$, with the score $g$ and the information $E_P g^2$. The mean of $P_{t,g}$ is
$$ \mu_P + t \, E_P [x g(x)] = \mu_P + t \, E_P [(x - \mu_P) g(x)] . $$ {#eq:cvlm-mean-curve}
By @thm:cvlm-convolution the bound for the mean in this small model is
$$ v_g = \frac{\big( E_P [(x - \mu_P) g(x)] \big)^2}{E_P g^2} . $$ {#eq:cvlm-vg}

An estimator that does not know the law must be good along all these curves. So the bound is at least the largest $v_g$ (@fig:cvlm-submodels).

::: theorem thm:cvlm-mean (The mean of an unknown law) {lean="none: rests on thm:cvlm-convolution"}
Let $P$ have the mean $\mu_P$ and the variance $\sigma^2 \in (0, \infty)$.

1. The supremum of $v_g$ over all bounded $g$ as above is $\sigma^2$.
2. Let there be one law $L$ such that for each such $g$ the estimators $T_n$ are regular for the mean at $t = 0$ in the model $(P_{t,g})$, with the limit law $L$. Then $L = N(0, \sigma^2) * M$ for some law $M$.
3. The sample mean is regular in this sense, with $L = N(0, \sigma^2)$.
:::

::: proof
*Part 1.* By the Cauchy-Schwarz inequality $v_g \le E_P (x - \mu_P)^2 = \sigma^2$. For $c > 0$ let $f_c(x) = (x - \mu_P) \mathbf{1}\{\lvert x - \mu_P \rvert \le c\}$ and $g_c = f_c - E_P f_c$. This function is bounded and has the mean $0$. As $c \to \infty$ we have $f_c \to x - \mu_P$, and $\lvert f_c \rvert \le \lvert x - \mu_P \rvert$. By dominated convergence $E_P f_c \to 0$, $E_P g_c^2 \to \sigma^2$ and $E_P [(x - \mu_P) g_c] \to \sigma^2$. So $v_{g_c} \to \sigma^2$.

*Part 2.* Let $g = g_c$ with a large $c$, so $v_g > 0$. By @thm:cvlm-convolution $L = N(0, v_g) * M_g$. So $\varphi_L(u) \, e^{\frac12 v_g u^2}$ is the characteristic function of $M_g$. For $c \to \infty$ these functions converge for every $u$ to $\varphi_L(u) \, e^{\frac12 \sigma^2 u^2}$, which is continuous at $0$. By @thm:chf-levy-continuity it is the characteristic function of a law $M$. So $\varphi_L$ is the product of the characteristic functions of $N(0, \sigma^2)$ and $M$.

*Part 3.* We have $\sqrt n \, (\bar X - \mu_P) = n^{-1/2} \sum_i a(X_i)$ with $a(x) = x - \mu_P$. The derivative of the mean along the curve is $E_P [a g]$ by @eq:cvlm-mean-curve. This is @eq:cvlm-condition. By @prop:cvlm-linear-regular the sample mean is regular with $L = N(0, E_P a^2)$.
:::

So without a model no regular estimator of the mean is better than the sample mean. With a model it can be: for a logistic law the bound is $3$ and the variance is $3.290$. The difference is what the knowledge of the model is worth.

::: figure fig:cvlm-submodels {fig=p7-cvlm-submodels width=0.98 panels=2}
Curves of laws through the exponential law $P$ with the mean $1$ and the variance $1$. (a) The density of $P$ (solid) and of $P_{t,g}$ for $t = 0.4$: for $g = \mathrm{sign}(x - \ln 2)$ (dashed) and for $g = g_c$ with $c = 2$ (thick, colored). (b) The bound $v_{g_c}$ of the curves with the direction $g_c$ against $c$. It goes up to the variance $1$ (dashed line). The dot is the bound $0.480$ of the sign.
:::

## The words of the general theory

The same proof works for a function of several means. Let $b \colon \mathcal{X} \to \mathbb{R}^d$ have finite second moments under $P$, and let the target be $\psi(P) = F(E_P b)$ with a differentiable $F$. Let $a = \dot F (b - E_P b)$, where $\dot F$ is the derivative of $F$ at $E_P b$. If $E_P a^2 > 0$, the theorem holds with $E_P a^2$ in place of $\sigma^2$ and with $F$ of the sample means in place of $\bar X$. The sample correlation is an example (@exr:cvlm-correlation).

The scores $g$ of all smooth curves through $P$ in a model span the *tangent space* of the model at $P$. If the model has $k$ parameters, its dimension is at most $k$. If nothing is known about $P$, it is the space of all $g \in L^2(P)$ with the mean $0$. The influence function with the least variance that satisfies the condition of @prop:cvlm-linear-regular for every curve lies in the closure of this space. It is the efficient influence function of the general theory, and here it is $x - \mu_P$. Models between these two cases, with one real parameter of interest and an unknown function, are called semiparametric. They are the subject of P16.

::: check chk:cvlm-beyond
1. Compute $v_g$ for $g = \mathrm{sign}(x - q)$, where $P$ has a continuous distribution function and $q$ is its median. Express it by $E_P \lvert x - q \rvert$.
2. Let it be known that $P$ is symmetric about its mean. Which functions $g$ are still admitted for curves with a fixed centre? Why can the bound be smaller than $\sigma^2$?
3. Why does part 2 ask for one law $L$ for all $g$?
:::
