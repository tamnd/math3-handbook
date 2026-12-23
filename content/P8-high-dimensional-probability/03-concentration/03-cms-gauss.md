---
title: Gauss space
---

The space $\mathbb{R}^n$ with the law $\gamma^n$ of a standard Gaussian vector is called Gauss space. A Lipschitz function of $g$ can depend on all $n$ coordinates in a complicated way. For the sum $\langle g, x \rangle$ we know the law, but for a general $f$ no coordinate can be separated from the others. The proof needs another property of the Gaussian law, the invariance under rotations.

::: theorem thm:cms-gauss (Gaussian concentration inequality) {lean="none: Mathlib has Fernique's theorem but no bound for Lipschitz functions"}
Let $f : \mathbb{R}^n \to \mathbb{R}$ be $L$-Lipschitz with $L > 0$. Then $f(g)$ is integrable,
$$ \mathbb{E} \exp\big( \lambda (f(g) - \mathbb{E} f(g)) \big) \le e^{\pi^2 L^2 \lambda^2 / 8} \qquad (\lambda \in \mathbb{R}) , $$ {#eq:cms-gauss-mgf}
and for all $t \ge 0$
$$ \mathbb{P}\big( f(g) - \mathbb{E} f(g) \ge t \big) \le \exp\Big( -\frac{2t^2}{\pi^2 L^2} \Big) . $$ {#eq:cms-gauss}
:::

This is the **Gaussian concentration inequality**. The function $-f$ is $L$-Lipschitz too, so the lower tail has the same bound, and $\mathbb{P}(\lvert f(g) - \mathbb{E} f(g) \rvert \ge t) \le 2 \exp(-2t^2/(\pi^2L^2))$. The dimension $n$ does not occur in the bound. The constant $2/\pi^2 = 0.203$ is not the best one. The linear function $f(x) = x_1$ shows that no number above $\frac12$ is possible, and Chapter 5 proves the theorem with $\frac12$.

## Smooth functions are enough

The proof uses the gradient of $f$, and a Lipschitz function such as $\lvert x \rvert$ does not have one at each point. So we first average $f$ over a small Gaussian cloud around each point.

::: lemma lem:cms-smoothing (Gaussian smoothing) {lean="none: Mathlib has convolutions, but not this statement"}
Let $f : \mathbb{R}^n \to \mathbb{R}$ be $L$-Lipschitz, let $\varepsilon > 0$, and put $f_\varepsilon(x) = \mathbb{E} f(x + \varepsilon g)$.

1. The function $f_\varepsilon$ is finite, and it has continuous partial derivatives of every order.
2. It is $L$-Lipschitz, so $\lvert \nabla f_\varepsilon(x) \rvert \le L$ for every $x$.
3. For every $x$, $\lvert f_\varepsilon(x) - f(x) \rvert \le \varepsilon L \, \mathbb{E} \lvert g \rvert \le \varepsilon L \sqrt n$.
:::

::: proof
Since $\lvert f(x + \varepsilon g) - f(x) \rvert \le \varepsilon L \lvert g \rvert$ and $\mathbb{E} \lvert g \rvert \le (\mathbb{E} \lvert g \rvert^2)^{1/2} = \sqrt n$, the mean is finite and part 3 holds. For part 2, $\lvert f_\varepsilon(x) - f_\varepsilon(y) \rvert \le \mathbb{E} \lvert f(x + \varepsilon g) - f(y + \varepsilon g) \rvert \le L \lvert x - y \rvert$. When the gradient exists, its length is the largest directional derivative, and each directional derivative is a limit of quotients of absolute value at most $L$.

For part 1 put the variable $x$ into the density. With $p(z) = (2\pi\varepsilon^2)^{-n/2} e^{-\lvert z \rvert^2/(2\varepsilon^2)}$,
$$ f_\varepsilon(x) = \int_{\mathbb{R}^n} f(y) \, p(y - x) \, dy . $$
A partial derivative of $p(y - x)$ in $x$ of any order is $q(y - x) \, p(y - x)$ with a polynomial $q$. Let $\lvert x \rvert < R$. Then $\lvert y \rvert^2 \le 2\lvert y - x \rvert^2 + 2R^2$, so the absolute value of this derivative is at most $C' (1 + \lvert y \rvert)^k e^{-\lvert y \rvert^2/(4\varepsilon^2)}$, where $C'$ and $k$ do not depend on $x$ and $y$. The product with $\lvert f(y) \rvert \le \lvert f(0) \rvert + L \lvert y \rvert$ is integrable. So we can differentiate under the integral sign, in one variable after the other (@thm:mct-parameter-derivative). The derivatives are continuous by dominated convergence (@thm:mct-dominated).
:::

## The rotation

Let $h$ be an independent copy of $g$. We compare $f(g)$ with $f(h)$ and not with the mean. A path leads from $h$ to $g$, and the fundamental theorem of calculus gives the difference of the values. The straight path is not good, because its points have other laws: the middle $\frac12(g + h)$ is too short. The quarter turn
$$ g_\varphi = h \cos\varphi + g \sin\varphi , \qquad \dot g_\varphi = - h \sin\varphi + g \cos\varphi \qquad (0 \le \varphi \le \tfrac\pi2) $$ {#eq:cms-rotation}
keeps the law. For each fixed $\varphi$ the pair $(g_\varphi, \dot g_\varphi)$ is the image of the Gaussian vector $(h, g)$ in $\mathbb{R}^{2n}$ under an orthogonal matrix. So it has the same law as $(h, g)$ (@prop:lind-gaussian-linear): the point $g_\varphi$ and the velocity $\dot g_\varphi$ are independent standard Gaussian vectors. @fig:cms-rotation shows the path for two points of the plane.

::: figure fig:cms-rotation {fig=p8-cms-rotation width=0.72}
Two points $h$ and $g$ in the plane, the path $g_\varphi$ of @eq:cms-rotation from $h$ to $g$, and the velocity $\dot g_\varphi$ at $\varphi = 30^\circ$ (scaled by $\frac12$). The dashed segment is the straight path. Its middle is $\frac1{\sqrt2}$ times the point $g_{45^\circ}$.
:::

::: proof (Proof of @thm:cms-gauss)
*Integrability.* Since $\lvert f(x) \rvert \le \lvert f(0) \rvert + L \sum \lvert x_i \rvert$ and $\mathbb{E} e^{a \lvert g_1 \rvert} \le 2e^{a^2/2}$, the variable $e^{\lambda f(g)}$ is integrable for each $\lambda$. So is $f(g)$.

*Step 1: smooth functions.* Let $f$ have continuous partial derivatives and $\lvert \nabla f \rvert \le L$. By the chain rule
$$ f(g) - f(h) = \int_0^{\pi/2} \langle \nabla f(g_\varphi), \dot g_\varphi \rangle \, d\varphi . $$ {#eq:cms-path}
The measure $\frac2\pi d\varphi$ on $[0, \frac\pi2]$ is a probability. Jensen's inequality (@prop:lsp-jensen) for the exponential function gives
$$ \exp\big( \lambda (f(g) - f(h)) \big) \le \frac2\pi \int_0^{\pi/2} \exp\Big( \frac{\pi\lambda}2 \langle \nabla f(g_\varphi), \dot g_\varphi \rangle \Big) \, d\varphi . $$
Take the mean and exchange it with the integral (@thm:fub-tonelli). For a fixed $\varphi$ the vectors $g_\varphi$ and $\dot g_\varphi$ are independent. For each fixed value $v$ of $\nabla f(g_\varphi)$ the variable $\langle v, \dot g_\varphi \rangle$ has the law $N(0, \lvert v \rvert^2)$, and $\mathbb{E} \exp(\frac{\pi\lambda}2 \langle v, \dot g_\varphi \rangle) = e^{\pi^2\lambda^2 \lvert v \rvert^2/8} \le e^{\pi^2\lambda^2L^2/8}$. So
$$ \mathbb{E} \exp\big( \lambda (f(g) - f(h)) \big) \le e^{\pi^2 L^2 \lambda^2/8} . $$ {#eq:cms-two-copies}

*Step 2: from the copy to the mean.* By independence the left side is $\mathbb{E} e^{\lambda f(g)} \cdot \mathbb{E} e^{-\lambda f(h)}$. By Jensen's inequality the second factor is at least $e^{-\lambda \mathbb{E} f(h)} = e^{-\lambda \mathbb{E} f(g)}$. This gives @eq:cms-gauss-mgf for smooth $f$.

*Step 3: all Lipschitz functions.* Let $f_\varepsilon$ be the functions of @lem:cms-smoothing. They are smooth with $\lvert \nabla f_\varepsilon \rvert \le L$, so @eq:cms-gauss-mgf holds for them. Since $\lvert f_\varepsilon - f \rvert \le \varepsilon L \sqrt n$ everywhere,
$$ \mathbb{E} \exp\big( \lambda (f(g) - \mathbb{E} f(g)) \big) \le e^{2 \lvert \lambda \rvert \varepsilon L \sqrt n} \, e^{\pi^2 L^2 \lambda^2 / 8} . $$
Let $\varepsilon \to 0$ for a fixed $n$.

*Step 4: the tail.* By Chernoff's bound (@thm:chernoff-bound) the probability in @eq:cms-gauss is at most $\exp(-\lambda t + \pi^2L^2\lambda^2/8)$ for each $\lambda \ge 0$. The choice $\lambda = 4t/(\pi^2L^2)$ gives the claim.
:::

The error $\varepsilon L \sqrt n$ depends on the dimension, but it is gone in the limit. The final bound is the same for all $n$. By @thm:sgv-equivalence the theorem says that $\lVert f(g) - \mathbb{E} f(g) \rVert_{\psi_2} \le CL$ (@exr:cms-psi2-lipschitz).

::: example ex:cms-maximum (The largest coordinate)
Let $f(x) = \max_i x_i$. For each $i$ we have $x_i \le y_i + \lvert x - y \rvert \le f(y) + \lvert x - y \rvert$, so $f$ is $1$-Lipschitz. Therefore
$$ \mathbb{P}\big( \big\lvert \max_i g_i - \mathbb{E} \max_i g_i \big\rvert \ge t \big) \le 2 e^{-2t^2/\pi^2} \qquad \text{for every } n . $$
The mean grows like $\sqrt{2 \log n}$ (@prop:sgv-gaussian-maximum), and the fluctuations stay bounded. A numerical integration gives these values.

| $n$ | $10$ | $100$ | $1{,}000$ | $10{,}000$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| mean of the maximum | $1.54$ | $2.51$ | $3.24$ | $3.85$ | $4.86$ |
| standard deviation | $0.587$ | $0.429$ | $0.351$ | $0.304$ | $0.248$ |

The standard deviation even decreases. The theorem uses only the Lipschitz constant, so it cannot see this.
:::

The same argument works for dependent variables. Let $X = Ag$ be a Gaussian vector with the mean $0$ and $\sigma^2 = \max_i \operatorname{Var}(X_i)$. The rows $a_i$ of $A$ have $\lvert a_i \rvert \le \sigma$, so $x \mapsto \max_i \langle a_i, x \rangle$ is $\sigma$-Lipschitz. If $\sigma > 0$, then
$$ \mathbb{P}\big( \big\lvert \max_i X_i - \mathbb{E} \max_i X_i \big\rvert \ge t \big) \le 2 \exp\Big( -\frac{2t^2}{\pi^2\sigma^2} \Big) . $$ {#eq:cms-gaussian-maximum}
Neither the number of the variables nor their covariances occur in the bound. Chapters 8, 10 and 12 use this for suprema of Gaussian processes.

::: check chk:cms-gauss
1. Let $A$ be an $n \times n$ matrix with the operator norm $\lVert A \rVert$. What is the least Lipschitz constant of $x \mapsto \lvert Ax \rvert$?
2. Where does the proof use that $g$ and $h$ are independent?
3. Which step of the proof fails for the straight path $(1 - s) h + s g$?
:::
