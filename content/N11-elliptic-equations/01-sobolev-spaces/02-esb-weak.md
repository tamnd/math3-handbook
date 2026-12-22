---
title: Weak derivatives
---

## The definition

::: definition def:esb-weak-derivative (Weak derivative)
Let $u \in L^1_{\mathrm{loc}}(U)$, and let $\alpha$ be a multi-index. A function $g \in L^1_{\mathrm{loc}}(U)$ is the **weak derivative** of $u$ of order $\alpha$, written $g = \partial^\alpha u$, if
$$ \int_U u \, \partial^\alpha \varphi \, dx = (-1)^{|\alpha|} \int_U g \, \varphi \, dx \qquad \text{for all } \varphi \in C_c^\infty(U) . $$ {#eq:esb-weak-derivative}
If the weak derivatives $\partial_i u$ exist for $i = 1, \dots, n$, then $\nabla u = (\partial_1 u, \dots, \partial_n u)$.
:::

In the language of N7 the function $u$ is a distribution, and it has the derivative $\partial^\alpha u$ as a distribution (@def:lcvx-derivative), always. It has a *weak* derivative if this distribution is a function. The sign and the symbol are the same. These facts follow at once.

- **The derivative is unique.** Two functions $g$ with @eq:esb-weak-derivative differ only on a null set (@prop:lcvx-function-determined). We do not distinguish them.
- **Classical derivatives are weak derivatives.** If $u \in C^k(U)$ and $|\alpha| \le k$, then integration by parts in one variable at a time gives @eq:esb-weak-derivative, since $\varphi$ is $0$ near the boundary of its support.
- **The derivative is local.** If $g = \partial^\alpha u$ on $U$, then this holds on each open subset of $U$, because it has fewer test functions.
- **The order does not matter.** If $\partial^\alpha u$ and $\partial^\beta(\partial^\alpha u)$ exist, then the latter is $\partial^{\alpha + \beta} u$. Put $\partial^\beta \varphi$ in place of $\varphi$.
- **Fewer smooth test functions suffice.** If @eq:esb-weak-derivative holds for test functions, it holds for all $\varphi$ of class $C^{|\alpha|}$ with compact support in $U$. Indeed $\varphi * \rho_\varepsilon \to \varphi$ uniformly with all derivatives up to this order, and the supports stay in one compact set.

::: example ex:esb-abs (The function $|x|$)
Let $u(x) = |x|$ on $(-1, 1)$. We split the integral at $0$ and integrate by parts on each side:
$$ \int_{-1}^1 |x| \, \varphi' \, dx = -\int_0^1 \varphi \, dx + \int_{-1}^0 \varphi \, dx = -\int_{-1}^1 \operatorname{sgn}(x) \, \varphi \, dx . $$
The boundary terms at $0$ are $0$, since $|x| = 0$ there. So $u' = \operatorname{sgn}$, the function with the values $\pm 1$.

There is no second weak derivative. If $g$ were one, then $\int g \varphi \, dx = -\int \operatorname{sgn}(x) \, \varphi' \, dx = 2 \varphi(0)$ for all test functions. For the $\varphi$ that are $0$ near $0$ this gives $g = 0$ almost everywhere on $(-1, 0)$ and on $(0, 1)$. Then $2\varphi(0) = 0$ for all $\varphi$, which is false. As a distribution $|x|'' = 2\delta$, and $\delta$ is not a function.
:::

@fig:esb-weak shows both sides of the definition as areas.

::: figure fig:esb-weak {fig=n11-esb-weak width=0.95}
(a) The hat function $u(x) = \max(1 - |x|, 0)$ and a test function $\varphi$. (b) The product $u \varphi'$ and the product $u' \varphi$, with the weak derivative $u' = -\operatorname{sgn} x$ on $(-1, 1)$. The shaded areas, counted with signs, add up to $0$.
:::

## Mollified functions

Let $u \in L^1_{\mathrm{loc}}(U)$ and $V \Subset U$, and let $\varepsilon$ be smaller than half the distance from $V$ to $\mathbb{R}^n \setminus U$. For $x \in V$ the convolution
$$ u_\varepsilon(x) = (u * \rho_\varepsilon)(x) = \int_{B_\varepsilon(x)} u(y) \, \rho_\varepsilon(x - y) \, dy $$
needs only values of $u$ in $U$. We may set $u = 0$ outside a compact subset of $U$, and then @thm:lcvx-mollifier-density says that $u_\varepsilon$ is smooth on $V$.

::: lemma lem:esb-mollify (The derivative of a mollified function)
If $u$ has the weak derivative $\partial^\alpha u$ on $U$, then $\partial^\alpha u_\varepsilon = (\partial^\alpha u) * \rho_\varepsilon$ on $V$.
:::

::: proof
Fix $x \in V$. The function $y \mapsto \rho_\varepsilon(x - y)$ is a test function on $U$, and $\partial_y^\alpha [\rho_\varepsilon(x - y)] = (-1)^{|\alpha|} (\partial^\alpha \rho_\varepsilon)(x - y)$. So @eq:esb-weak-derivative gives
$$ \partial^\alpha u_\varepsilon(x) = \int_U u(y) \, (\partial^\alpha \rho_\varepsilon)(x - y) \, dy = \int_U \partial^\alpha u(y) \, \rho_\varepsilon(x - y) \, dy . $$
:::

In words: a smoothed function has the smoothed derivative. Most facts about weak derivatives come from this lemma: prove them for smooth functions and let $\varepsilon \to 0$. Here is the first one.

::: proposition prop:esb-constant (The gradient zero)
Let $U$ be connected, and let $u \in L^1_{\mathrm{loc}}(U)$ have the weak gradient $\nabla u = 0$. Then there is a constant $c$ with $u = c$ almost everywhere on $U$.
:::

On a ball $B \Subset U$ the smooth functions $u_\varepsilon$ have the gradient $0$, so they are constants $c_\varepsilon$, and they converge to $u$ in $L^1(B)$. This gives a constant on each ball. @exr:esb-constant completes the proof.

## The Cantor function

A function that is differentiable almost everywhere need not have a weak derivative. The step function of @pit:esb-almost jumps. The next example is continuous.

::: example ex:esb-cantor (Continuous, and flat almost everywhere)
The Cantor function $c$ on $(0, 1)$ is continuous and increasing from $0$ to $1$, and it is constant on each interval that is removed in the construction of the Cantor set. These intervals have the total length $1$, so $c' = 0$ almost everywhere (@prop:ldiff-cantor).

Suppose that $c$ has a weak derivative $g$. On each removed interval $c$ is constant, so $g = 0$ there. Hence $g = 0$ almost everywhere on $(0, 1)$, and $c$ is constant by @prop:esb-constant. This is false. So $c$ has no weak derivative, and its classical derivative does not describe its growth.
:::

In dimension $1$ the theory of N6 answers the question completely. A function on a bounded interval has a weak derivative in $L^1$ exactly if it agrees almost everywhere with an absolutely continuous function (@thm:ldiff-ftc and @exr:esb-interval). In higher dimensions a function with weak derivatives in $L^p$ is absolutely continuous on almost all lines parallel to the axes (@exr:esb-lines). But it need not be continuous, as the next section shows.

::: check chk:esb-weak
1. Does $u(x) = |x|^{1/2}$ have a weak derivative on $(-1, 1)$? And $u(x) = |x|^{-1/2}$?
2. Let $u(x, y) = f(x)$ on the unit square, where $f$ is the step function with $f = 0$ for $x < \frac12$ and $f = 1$ for $x > \frac12$. Which of $\partial_1 u$, $\partial_2 u$ and $\partial_1 \partial_2 u$ exist as weak derivatives?
3. Where does the proof in @ex:esb-cantor use that the removed intervals have the total length $1$?
:::
