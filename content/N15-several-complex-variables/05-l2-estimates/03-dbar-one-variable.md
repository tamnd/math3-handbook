---
title: One variable
---

In the plane the method is short. We can use test functions only, and no question about domains of operators comes up. The result answers the first question of @sec:dbar-opening for every open set and for many weights.

Let $D \subseteq \mathbb{C}$ be open and $\varphi \in C^\infty(D)$ real. In one variable we write $\partial = \frac{\partial}{\partial z}$ and $\bar\partial = \frac{\partial}{\partial \bar z}$, and $\varphi_{z \bar z} = \partial \bar\partial \varphi$, which is $\frac14 \Delta \varphi$. The inner product with the weight is
$$ (g, f)_\varphi = \int_D \bar g \, f \, e^{-\varphi} \, d\lambda . $$

## An identity

For a function $\alpha$ of class $C^1$ let
$$ \delta \alpha = e^{\varphi} \, \partial (e^{-\varphi} \alpha) = \partial \alpha - (\partial \varphi) \, \alpha . $$ {#eq:dbar-delta-one}
Let $v$ and $\alpha$ be of class $C^1$ on $D$, one of them with compact support. The integral of $\bar\partial(\bar\alpha \, v \, e^{-\varphi})$ is 0, and $\bar\partial(\bar\alpha \, e^{-\varphi})$ is the conjugate of $\partial(\alpha e^{-\varphi}) = e^{-\varphi} \delta \alpha$. So
$$ (\alpha, \bar\partial v)_\varphi = - (\delta \alpha, v)_\varphi . $$ {#eq:dbar-parts-one}
For $\varphi = \lvert z \rvert^2$ it is $- \delta \alpha = \bar z \alpha - \partial \alpha$. With $\alpha = 1$ and $v = \bar z$, which decay fast enough against the weight, both sides of @eq:dbar-parts-one are $\pi$: the left side is $\int e^{-\lvert z \rvert^2}$, and the right side is $\int \lvert z \rvert^2 e^{-\lvert z \rvert^2}$.

The operators $\delta$ and $\bar\partial$ do not commute. For $\alpha \in C^2(D)$ the product rule gives
$$ \delta \bar\partial \alpha - \bar\partial \delta \alpha = - (\partial \varphi) \, \bar\partial \alpha + \bar\partial \big( (\partial \varphi) \, \alpha \big) = \varphi_{z \bar z} \, \alpha . $$ {#eq:dbar-commutator-one}

::: lemma lem:dbar-identity-one (The identity in one variable) {lean="none: not in Mathlib"}
For $\alpha \in C^2(D)$ with compact support
$$ \int_D \lvert \delta \alpha \rvert^2 e^{-\varphi} \, d\lambda = \int_D \lvert \bar\partial \alpha \rvert^2 e^{-\varphi} \, d\lambda + \int_D \varphi_{z \bar z} \, \lvert \alpha \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-identity-one}
:::

::: proof
By @eq:dbar-parts-one with $v = \delta \alpha$, then @eq:dbar-commutator-one, the left side is
$$ (\delta \alpha, \delta \alpha)_\varphi = - (\alpha, \bar\partial \delta \alpha)_\varphi = - (\alpha, \delta \bar\partial \alpha)_\varphi + (\alpha, \varphi_{z \bar z} \, \alpha)_\varphi . $$
The conjugate of @eq:dbar-parts-one, with $\bar\partial \alpha$ in the place of $\alpha$ and $v = \alpha$, is $(\bar\partial \alpha, \bar\partial \alpha)_\varphi = - (\alpha, \delta \bar\partial \alpha)_\varphi$.
:::

If $\varphi_{z \bar z} > 0$, both terms on the right are $\ge 0$. We drop the first one and get a lower bound for the adjoint.

## The theorem

Let $f$ be a measurable function on $D$ that is integrable on compact sets. We say that a function $u \in L^1_{\mathrm{loc}}(D)$ solves $\bar\partial u = f$ if this is true for the distributions (@def:lcvx-derivative), that is
$$ - \int_D u \, \bar\partial \beta \, d\lambda = \int_D f \, \beta \, d\lambda \qquad \text{for all } \beta \in C^\infty_c(D) . $$ {#eq:dbar-weak-one}
For $u \in C^1(D)$ this is the old meaning, by integration by parts.

::: theorem thm:dbar-one-variable (The weighted estimate in the plane) {lean="none: not in Mathlib"}
Let $D \subseteq \mathbb{C}$ be open, and let $\varphi \in C^\infty(D)$ be a real function with $\varphi_{z \bar z} > 0$ on $D$. Let $f$ be a measurable function on $D$ with
$$ N^2 = \int_D \frac{\lvert f \rvert^2}{\varphi_{z \bar z}} \, e^{-\varphi} \, d\lambda < \infty . $$
Then there is a measurable function $u$ on $D$ with $\bar\partial u = f$ in the sense of distributions and
$$ \int_D \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \int_D \frac{\lvert f \rvert^2}{\varphi_{z \bar z}} \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-one-bound}
:::

::: proof
On a compact set $K \subset D$ the function $e^{-\varphi} / \varphi_{z \bar z}$ has a positive minimum. So $f \in L^2(K)$, and $f$ is integrable on $K$ by the Cauchy-Schwarz inequality. In the same way each $u$ with a finite left side in @eq:dbar-one-bound is integrable on compact sets.

*The dual inequality.* For $\alpha \in C^\infty_c(D)$ the Cauchy-Schwarz inequality and @lem:dbar-identity-one give
$$ \lvert (f, \alpha)_\varphi \rvert^2 = \left\lvert \int_D \frac{\bar f}{\sqrt{\varphi_{z \bar z}}} \, \sqrt{\varphi_{z \bar z}} \, \alpha \, e^{-\varphi} \, d\lambda \right\rvert^2 \le N^2 \int_D \varphi_{z \bar z} \, \lvert \alpha \rvert^2 e^{-\varphi} \, d\lambda \le N^2 \, \lVert \delta \alpha \rVert_\varphi^2 . $$

*The functional.* Let $V$ be the space of all $- \delta \alpha$ with $\alpha \in C^\infty_c(D)$, in the Hilbert space $H$ of the measurable functions $u$ with $\int \lvert u \rvert^2 e^{-\varphi} d\lambda < \infty$. By the dual inequality $\ell(- \delta \alpha) = (f, \alpha)_\varphi$ is a well defined linear functional on $V$ with $\lvert \ell(h) \rvert \le N \, \lVert h \rVert_\varphi$. It extends to the closure of $V$. By @thm:hilb-riesz-frechet there is $u \in H$ with $\lVert u \rVert_\varphi \le N$ and $(u, - \delta \alpha)_\varphi = (f, \alpha)_\varphi$ for all $\alpha$.

*The equation.* Let $\beta \in C^\infty_c(D)$ be given. We put $\alpha = \bar\beta \, e^{\varphi}$. Then $\bar\alpha \, e^{-\varphi} = \beta$, and the conjugate of $e^{-\varphi} \delta \alpha = \partial \bar\beta$ is $\bar\partial \beta$. The conjugate of the last equation is $(- \delta \alpha, u)_\varphi = (\alpha, f)_\varphi$, and this is @eq:dbar-weak-one.
:::

The example of @sec:dbar-opening shows that no constant smaller than 1 is possible in @eq:dbar-one-bound. For $D = \mathbb{C}$, $\varphi = \lvert z \rvert^2$ and $f = 1$ the right side is $\pi$. By @lem:dbar-weyl below, each solution is $\bar z + h$ with $h$ entire, and by @eq:dbar-pythagoras its norm squared is at least $\pi$.

::: example ex:dbar-powers (A second right side)
Let $f = \bar z$ on $\mathbb{C}$ with $\varphi = \lvert z \rvert^2$. The right side of @eq:dbar-one-bound is $\pi$, as in @eq:dbar-pi-pi. The function $u = \frac12 \bar z^2$ solves the equation, and
$$ \int_{\mathbb{C}} \tfrac14 \lvert z \rvert^4 e^{-\lvert z \rvert^2} \, d\lambda = \frac{2\pi}{4} \int_0^\infty r^5 e^{-r^2} \, dr = \frac{2\pi}{4} \cdot 1 = \frac{\pi}{2} . $$
It is orthogonal to the entire functions, since $z^2 h(z)$ has the mean 0 over circles. So it is the solution of least norm, and here the estimate is not sharp.
:::

::: example ex:dbar-disc (The best weight for the disc)
Now let $D = \Delta$ and $f = 1$, and look for a solution with a small integral $\int_\Delta \lvert u \rvert^2 d\lambda$ without a weight. The theorem needs a weight with $\varphi_{z \bar z} > 0$. We take $\varphi = t \lvert z \rvert^2$ and use $e^{-t} \le e^{-\varphi} \le 1$ on $\Delta$:
$$ \int_\Delta \lvert u \rvert^2 \, d\lambda \le e^t \int_\Delta \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le e^t \int_\Delta \frac{e^{-t \lvert z \rvert^2}}{t} \, d\lambda = \frac{(e^t - 1) \, \pi}{t^2} . $$ {#eq:dbar-disc-bound}
@fig:dbar-constant shows the right side. The least value is $4.851$, at $t = 1.594$. The solution of least norm is again $\bar z$, with the integral $\frac{\pi}{2} = 1.571$. So the bound is too large by a factor of about 3. But it holds for each $f$: with $t = 1$ we get $\int_\Delta \lvert u \rvert^2 d\lambda \le e \int_\Delta \lvert f \rvert^2 d\lambda$.
:::

::: figure fig:dbar-constant {fig=n15-dbar-constant width=0.7}
The bound $(e^t - 1) \pi / t^2$ of @eq:dbar-disc-bound as a function of $t$, with its least value at $t = 1.594$, and the line at the height $\frac{\pi}{2}$ of the least solution.
:::

## What changes in several variables

The set $D$ was any open set. For $n \ge 2$ a theorem of this form is false. By @prop:hart-punctured there are domains on which a smooth form $f$ satisfies $\bar\partial f = 0$, although $\bar\partial u = f$ has no solution. (See @ex:dbar-shell.)

The proof breaks at the identity. For a $(0, 1)$-form $\alpha$ in several variables its right side gets the extra term $- \int \lvert \bar\partial \alpha \rvert^2 e^{-\varphi}$ with the wrong sign (@prop:dbar-identity). This term is 0 only if $\bar\partial \alpha = 0$. So we must project test forms onto the kernel of $\bar\partial$, as in @lem:dbar-functional. The projection need not have compact support. For this reason we need the operators with their exact domains.

::: check chk:dbar-one-variable
1. Compute $\delta \alpha$ for $\varphi = \lvert z \rvert^2$ and $\alpha = \bar z$, and check @eq:dbar-commutator-one for this $\alpha$.
2. Where does the proof of @thm:dbar-one-variable use that $\varphi_{z \bar z} > 0$?
3. Let $f = 1$ on the disc of radius $R$. How does the least value of the bound in @ex:dbar-disc change?
:::
