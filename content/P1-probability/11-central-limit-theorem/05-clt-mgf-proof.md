---
title: A proof with moment generating functions
---

We can now prove the central limit theorem for each law with an mgf. The proof is short, because the work is in the continuity theorem and in Taylor's theorem. Its idea is the following. Near 0, every mgf of a variable with the mean 0 and the variance 1 looks like $1 + \frac{t^2}{2}$. The $n$th power of $1 + \frac{t^2}{2n}$ tends to $e^{t^2/2}$, which is the mgf of the standard normal law. All other features of the law disappear in the limit.

::: theorem thm:clt-mgf (Central limit theorem, mgf form)
Let $X_1, X_2, \ldots$ be i.i.d. with the mean $\mu$ and the variance $\sigma^2 > 0$, and suppose that $M_{X_1}(t)$ is finite for $|t| < t_0$, for some $t_0 > 0$. Let $Z_n = \frac{S_n - n\mu}{\sigma\sqrt n}$. Then $Z_n \xrightarrow{d} Z$ with $Z$ standard normal, and
$$ \sup_{x \in \mathbb{R}} \big| \mathbb{P}(Z_n \le x) - \Phi(x) \big| \to 0 . $$
:::

::: proof
Let $Y_i = \frac{X_i - \mu}{\sigma}$. The $Y_i$ are i.i.d. with $\mathbb{E}[Y_i] = 0$ and $\mathbb{E}[Y_i^2] = 1$, and $Z_n = \frac{1}{\sqrt n}(Y_1 + \cdots + Y_n)$. Their mgf $M_Y(s) = e^{-s\mu/\sigma} M_{X_1}(\frac{s}{\sigma})$ is finite for $|s| < s_0 = \sigma t_0$.

Step 1: the mgf near 0. By @thm:mgf-moments, $M_Y$ has derivatives of all orders on $(-s_0, s_0)$, with $M_Y(0) = 1$, $M_Y'(0) = \mathbb{E}[Y] = 0$ and $M_Y''(0) = \mathbb{E}[Y^2] = 1$. Taylor's theorem with the Peano remainder (@thm:taylor-peano), of the order 2, gives
$$ M_Y(s) = 1 + \frac{s^2}{2} + \rho(s) s^2 , \qquad \rho(s) \to 0 \text{ as } s \to 0 . $$ {#eq:clt-mgf-taylor}

Step 2: the mgf of $Z_n$. The $Y_i$ are independent, so by @thm:mgf-sum-independent,
$$ M_{Z_n}(t) = \mathbb{E}\big[e^{(t/\sqrt n)(Y_1 + \cdots + Y_n)}\big] = M_Y\Big(\frac{t}{\sqrt n}\Big)^n \quad \text{for } |t| < s_0 . $$

Step 3: the limit. Fix $t$ with $|t| < s_0$. By @eq:clt-mgf-taylor with $s = \frac{t}{\sqrt n}$,
$$ M_Y\Big(\frac{t}{\sqrt n}\Big) = 1 + \frac{c_n}{n} , \qquad c_n = \frac{t^2}{2} + t^2 \rho\Big(\frac{t}{\sqrt n}\Big) . $$
Since $\frac{t}{\sqrt n} \to 0$, we have $c_n \to \frac{t^2}{2}$. By @lem:clt-exp-limit, $M_{Z_n}(t) \to e^{t^2/2}$.

Step 4: the conclusion. By @prop:mgf-normal, $e^{t^2/2}$ is the mgf of the standard normal law. The continuity theorem (@thm:mgf-continuity) gives $Z_n \xrightarrow{d} Z$. The limit $\Phi$ is continuous, so the convergence holds at every $x$, and Pólya's theorem (@prop:clt-polya) makes it uniform.
:::

::: lean thm:clt-mgf
:::

The proof used only $M_Y'(0) = 0$ and $M_Y''(0) = 1$, and so it used only the mean and the variance. This is why the limit is the same for all laws. The existence of the mgf is a technical condition, which @sec:clt-general removes.

## Watching the limit

@fig:clt-mgf-taylor shows step 3 for two laws. For a fair sign $Y = \pm 1$, the mgf is $M_Y(s) = \cosh s$, and $\ln M_{Z_n}(t) = n \ln\cosh\frac{t}{\sqrt n}$. For an exponential variable with the mean 1, $Y = X - 1$ has the mgf $\frac{e^{-s}}{1 - s}$ for $s < 1$, and $\ln M_{Z_n}(t) = -t\sqrt n - n\ln\big(1 - \frac{t}{\sqrt n}\big)$ for $t < \sqrt n$.

::: figure fig:clt-mgf-taylor {fig=p1-mgf-taylor width=1}
The logarithm of the mgf of $Z_n$, with the limit $\frac{t^2}{2}$ (dashed). (a) Fair signs, $n = 1, 4, 16$; at $t = 2$ the values are $1.325$, $1.735$ and $1.922$, against the limit 2. (b) Exponential variables with the mean 1, $n = 4, 16, 64$; at $t = 1.5$ the values are $2.545$, $1.520$ and $1.289$, against $1.125$. The curves of (b) end at $t = \sqrt n$, where the mgf becomes infinite.
:::

The curves of (a) are below the limit, and those of (b) are above it. The next terms of the expansion explain both. Expand the logarithm of $M_Y$ one order further. With $\mathbb{E}[Y^3] = \gamma$,
$$ \ln M_Y(s) = \frac{s^2}{2} + \frac{\gamma s^3}{6} + O(s^4) , \qquad \ln M_{Z_n}(t) = n \ln M_Y\Big(\frac{t}{\sqrt n}\Big) = \frac{t^2}{2} + \frac{\gamma t^3}{6\sqrt n} + O\Big(\frac{t^4}{n}\Big) . $$
For the sign, $\gamma = 0$, and the first correction is $-\frac{t^4}{12n}$, of the order $\frac1n$. For the exponential law, $\gamma = 2$, and the correction $\frac{t^3}{3\sqrt n}$ is of the order $\frac{1}{\sqrt n}$. At $t = 1.5$ and $n = 64$, it is $0.14$, and the difference in the figure is $0.16$. The skew $\frac{\gamma}{\sqrt n}$ of @sec:clt-statement appears again, as the second term of an expansion.

::: example ex:clt-mgf-uniform (Sums of uniform variables)
Let $U$ be uniform on $[-1, 1]$, with the mean 0 and the variance $\frac13$. Then $Y = \sqrt3 \, U$ has the variance 1 and the mgf
$$ M_Y(s) = \frac{\sinh(\sqrt3 s)}{\sqrt3 s} = 1 + \frac{s^2}{2} + \frac{3s^4}{40} + \cdots . $$
So $\ln M_{Z_n}(t) = n\ln M_Y(\frac{t}{\sqrt n}) = \frac{t^2}{2} - \frac{t^4}{20 n} + \cdots$, because $\ln(1 + y) = y - \frac{y^2}{2} + \cdots$ and $\frac{3}{40} - \frac{1}{8} = -\frac{1}{20}$. The law is symmetric, so the error is of the order $\frac1n$. A sum of 12 uniform variables on $[0, 1]$, minus 6, has the mean 0 and the variance 1. Old computer programs used it to draw normal variables, and Chapter 13 gives better methods.
:::

::: check chk:clt-mgf-proof
1. Where does the proof use that the $X_i$ are independent? Where does it use that they have the same law?
2. Let $Y = \pm 1$ with the probabilities $\frac12$. Show that $\cosh(\frac{t}{\sqrt n})^n \to e^{t^2/2}$ directly from the series of $\cosh$.
3. In step 3, why is it necessary that $\rho(s) \to 0$, and not only that $\rho$ is bounded?
:::
