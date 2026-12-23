---
title: Herbst's argument
---

Let $F(\lambda) = \mathbb{E} e^{\lambda Z}$ be the moment generating function of $Z$. For $\lambda \ne 0$ the entropy of $e^{\lambda Z}$ contains only $F$ and its derivative:
$$ \operatorname{Ent}(e^{\lambda Z}) = \lambda F'(\lambda) - F(\lambda) \log F(\lambda) = \lambda^2 F(\lambda) \, \frac{d}{d\lambda} \Big( \frac{\log F(\lambda)}{\lambda} \Big) . $$ {#eq:lsi-herbst-identity}
So a bound for the entropy is a differential inequality for $\log F$, and we can integrate it. This is the **Herbst argument**.

::: lemma lem:lsi-herbst (From the entropy to the mgf) {lean="none: planned"}
Let $v \ge 0$, let $F(\lambda) = \mathbb{E} e^{\lambda Z}$ be finite for all $\lambda \in \mathbb{R}$, and let
$$ \operatorname{Ent}(e^{\lambda Z}) \le \frac{\lambda^2 v}{2} \, \mathbb{E} e^{\lambda Z} \qquad \text{for all } \lambda > 0 . $$ {#eq:lsi-herbst-hypothesis}
Then $\mathbb{E} e^{\lambda(Z - \mathbb{E}Z)} \le e^{\lambda^2 v/2}$ for $\lambda \ge 0$. If $v > 0$, then $\mathbb{P}(Z - \mathbb{E}Z \ge t) \le e^{-t^2/(2v)}$ for $t \ge 0$.
:::

::: proof
For the law with the density $e^{\lambda Z} / F(\lambda)$ the mgf of $Z$ is $s \mapsto F(\lambda + s)/F(\lambda)$. By @thm:mgf-moments its derivatives at $s = 0$ give $F'(\lambda) = \mathbb{E}[Z e^{\lambda Z}]$ and $F''(\lambda) = \mathbb{E}[Z^2 e^{\lambda Z}]$. So @eq:lsi-herbst-identity is correct, and the hypothesis says that $K(\lambda) = \frac1\lambda \log F(\lambda)$ has $K'(\lambda) \le \frac v2$ for $\lambda > 0$. For $\lambda \to 0$, $K(\lambda)$ tends to the derivative of $\log F$ at $0$, which is $\mathbb{E}Z$. Therefore $K(\lambda) \le \mathbb{E}Z + \frac{v\lambda}{2}$, and this is the bound for the mgf. By @thm:chernoff-bound the probability is at most $e^{\lambda^2v/2 - \lambda t}$. Take $\lambda = t/v$.
:::

@fig:lsi-herbst shows $K(\lambda)$ for three functions in Gauss space, with $Z - \mathbb{E}Z$ in the place of $Z$.

::: figure fig:lsi-herbst {fig=p8-lsi-herbst width=0.8 panels=1}
The function $K(\lambda) = \frac1\lambda \log \mathbb{E} e^{\lambda(Z - \mathbb{E}Z)}$ for three $1$-Lipschitz functions $Z$ of a Gaussian vector. Dashed: one coordinate, which gives the bound $\frac\lambda2$ exactly. Solid: the absolute value of one coordinate. Dotted: the largest of $10$ coordinates.
:::

::: theorem thm:lsi-herbst (Gaussian concentration with the best constant) {lean="none: rests on thm:lsi-gauss"}
Let $f : \mathbb{R}^n \to \mathbb{R}$ be $L$-Lipschitz with $L > 0$. Then $\mathbb{E} e^{\lambda(f(g) - \mathbb{E}f(g))} \le e^{\lambda^2L^2/2}$ for all $\lambda \in \mathbb{R}$, and for $t \ge 0$
$$ \mathbb{P}\big( f(g) - \mathbb{E} f(g) \ge t \big) \le e^{-t^2/(2L^2)} . $$ {#eq:lsi-herbst}
The same bound holds for $\mathbb{P}(f(g) - \mathbb{E}f(g) \le -t)$.
:::

::: proof
First let $f$ also be continuously differentiable, so $\lvert \nabla f \rvert \le L$. We have $\lvert f(x) \rvert \le \lvert f(0) \rvert + L \lvert x_1 \rvert + \cdots + L \lvert x_n \rvert$, so $\mathbb{E} e^{\lambda f(g)}$ is finite for all $\lambda$, and $e^{\lambda f(g)/2}$ is square integrable. Use @thm:lsi-gauss for the function $e^{\lambda f/2}$. Its gradient is $\frac\lambda2 e^{\lambda f/2} \nabla f$, and so
$$ \operatorname{Ent}\big( e^{\lambda f(g)} \big) \le 2 \cdot \frac{\lambda^2}{4} \, \mathbb{E}\big[ \lvert \nabla f(g) \rvert^2 e^{\lambda f(g)} \big] \le \frac{\lambda^2 L^2}{2} \, \mathbb{E} e^{\lambda f(g)} . $$
@lem:lsi-herbst with $v = L^2$ gives both bounds for $\lambda \ge 0$. The function $-f$ gives the other sign.

For a general $f$ take the smooth functions $f_\delta$ of @lem:cms-smoothing. They are $L$-Lipschitz, and $\lvert f_\delta - f \rvert \le \delta L \sqrt n$ everywhere. So the bound for the mgf of $f_\delta(g)$ gives the one for $f(g)$ as $\delta \to 0$. The tail bound follows as in @lem:lsi-herbst.
:::

The exponent of @thm:cms-gauss was $\frac{2}{\pi^2} t^2/L^2$, and $\frac{2}{\pi^2} = 0.203$. The constant $\frac12$ is the best one. For $f(x) = x_1$ the bound for the mgf is an equality. If the tails of a standard normal $g_1$ were at most $e^{-at^2}$ with some $a > \frac12$, then $\mathbb{E} e^{g_1^2/2}$ would be finite, but it is infinite.

## Bounded differences

The method that we used has three parts: an inequality for the entropy over one coordinate, @thm:lsi-tensorization, and Herbst's argument. It is called the **entropy method**. It also works for variables that have no derivatives.

::: theorem thm:lsi-bounded-differences (Bounded differences inequality) {lean="none: rests on thm:lsi-tensorization"}
Let $f$ be measurable, and let $\lvert f(x) - f(y) \rvert \le c_i$ for all $x$, $y$ that differ only in the coordinate $i$, where $\sum c_i^2 > 0$. Then for $t \ge 0$
$$ \mathbb{P}\big( f(X) - \mathbb{E} f(X) \ge t \big) \le \exp\Big( - \frac{2t^2}{\sum_{i=1}^n c_i^2} \Big) . $$ {#eq:lsi-bounded-differences}
:::

::: proof
Let $U$ be a random variable with values in an interval of length $\ell$, and let $\psi(\lambda) = \log \mathbb{E} e^{\lambda U}$. By @eq:lsi-herbst-identity
$$ \frac{\operatorname{Ent}(e^{\lambda U})}{\mathbb{E} e^{\lambda U}} = \lambda \psi'(\lambda) - \psi(\lambda) = \int_0^\lambda s \, \psi''(s) \, ds . $$
By the formulas for $F'$ and $F''$ in the proof of @lem:lsi-herbst, $\psi''(s)$ is the variance of $U$ for the law with the density $e^{sU} / \mathbb{E}e^{sU}$. It is at most $\ell^2/4$, because the distance of $U$ from the midpoint of the interval is at most $\ell/2$. So the quotient is at most $\lambda^2 \ell^2 / 8$ for $\lambda > 0$.

The function $f$ is bounded, because $\lvert f(x) - f(y) \rvert \le \sum c_i$. Let $Z = f(X)$. For fixed $X_j$, $j \ne i$, the values of $Z$ lie in an interval of length $c_i$. So $\operatorname{Ent}^{(i)}(e^{\lambda Z}) \le \frac18 \lambda^2 c_i^2 \, \mathbb{E}^{(i)} e^{\lambda Z}$. Take means and sum over $i$. By @thm:lsi-tensorization the hypothesis of @lem:lsi-herbst holds with $v = \frac14 \sum c_i^2$.
:::

@prop:mart-azuma gave this with $\frac{t^2}{2 \sum c_i^2}$ in the exponent, four times less. For the sum of $n$ random signs, $c_i = 2$ and the exponent is $\frac{t^2}{2n}$. For $t = s \sqrt n$ this is $\frac{s^2}{2}$, the exponent of the normal law. By the central limit theorem no larger constant is possible for all $n$.

::: check chk:lsi-herbst
1. What does @thm:lsi-herbst give for the largest of $n$ standard normal variables? For which $t$ is the bound for one tail below $0.01$?
2. Why is it not enough in @lem:lsi-herbst to know @eq:lsi-herbst-hypothesis, without a finite $F$?
:::
