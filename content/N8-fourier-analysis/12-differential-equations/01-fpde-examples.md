---
title: Equations that become algebra
---

The transform turns $\partial_j$ into the multiplication by $2\pi i \xi_j$ (@prop:tdis-rules). So it turns the Laplacian $\Delta = \partial_1^2 + \dots + \partial_n^2$ into the multiplication by $\sum_j (2\pi i \xi_j)^2 = -4\pi^2 |\xi|^2$. This holds for every tempered distribution.

## Four equations

Let $u(x, t)$ depend on $x \in \mathbb{R}^n$ and on a time $t$. We take the transform in $x$ only, for each fixed $t$, and write $\hat u(\xi, t)$ for the result. The derivatives in $t$ stay derivatives. This is what happens to the four equations of the chapter. In the third one $n = 1$, and a second space variable $y > 0$ takes the place of the time.

| Equation | At the frequency $\xi$ | Factor of $\hat f(\xi)$ |
| --- | --- | --- |
| heat, $u_t = \Delta u$ | $\hat u_t = -4\pi^2 \lvert\xi\rvert^2 \hat u$ | $e^{-4\pi^2 t \lvert\xi\rvert^2}$ |
| waves, $u_{tt} = \Delta u$ | $\hat u_{tt} = -4\pi^2 \lvert\xi\rvert^2 \hat u$ | $\cos(2\pi t \lvert\xi\rvert)$ |
| Laplace, $u_{xx} + u_{yy} = 0$ | $\hat u_{yy} = 4\pi^2 \xi^2 \hat u$ | $e^{-2\pi y \lvert\xi\rvert}$ |
| Schrödinger, $i u_t + \Delta u = 0$ | $\hat u_t = -4\pi^2 i \lvert\xi\rvert^2 \hat u$ | $e^{-4\pi^2 i t \lvert\xi\rvert^2}$ |

In each row $f$ is the function $u$ at $t = 0$, or at $y = 0$. The equation for waves is of second order in $t$, so it also needs the initial velocity $u_t = g$ at $t = 0$. The table shows the solution for $g = 0$. Laplace's equation has two solutions at each $\xi \ne 0$. The other one, $e^{2\pi y |\xi|}$, grows faster than any power of $|\xi|$, and we drop it. Section 12.4 says which condition on $u$ allows this.

::: example ex:fpde-transport (Pure transport)
Let $c \in \mathbb{R}$, and let $u_t + c \, u_x = 0$ on the line with $u(x, 0) = f(x)$. At the frequency $\xi$ this is $\hat u_t = -2\pi i c \xi \, \hat u$, so $\hat u(\xi, t) = e^{-2\pi i c t \xi} \hat f(\xi)$. By the rule for translations (@prop:tdis-rules) this is the transform of
$$ u(x, t) = f(x - ct) . $$
The graph of $f$ moves with the speed $c$ and keeps its shape. All frequencies turn at a rate proportional to $\xi$, and this keeps them together. In Section 12.6 the rate is $\xi^2$, and the shape is lost.
:::

## What a solution is

The table is a calculation, not yet a proof. For $f \in \mathcal{S}(\mathbb{R}^n)$ we shall check the equation in the classical sense. For rougher data we let $u(t)$ be a tempered distribution for each $t$. We call the family $u(t)$, for $t$ in an interval $J$, *bounded* if there are $C$ and $N$ with $|u(t)(\psi)| \le C q_N(\psi)$ for all $t \in J$ and all $\psi \in \mathcal{S}(\mathbb{R}^n)$. Here $q_N$ is the sum of seminorms from @eq:tdis-qn. The derivative $u'(t)$ is taken after pairing: $u'(t)(\psi)$ is the derivative of the number $u(t)(\psi)$.

::: lemma lem:fpde-product (A product rule)
Let $v(t) \in \mathcal{S}'(\mathbb{R}^n)$, for $t \in J$, be a bounded family. Let $t \mapsto v(t)(\psi)$ be continuous on $J$ for each $\psi \in \mathcal{S}(\mathbb{R}^n)$ and differentiable at $s \in J$, with the derivative $v'(s)(\psi)$. Let $\varphi_t \in \mathcal{S}(\mathbb{R}^n)$ with $\frac{\varphi_t - \varphi_s}{t - s} \to \varphi_s'$ in $\mathcal{S}(\mathbb{R}^n)$ as $t \to s$. Then $t \mapsto v(t)(\varphi_t)$ has the derivative $v'(s)(\varphi_s) + v(s)(\varphi_s')$ at $s$.
:::

::: proof
For $t \ne s$ we have
$$ \frac{v(t)(\varphi_t) - v(s)(\varphi_s)}{t - s} = v(t) \Big( \frac{\varphi_t - \varphi_s}{t - s} - \varphi_s' \Big) + v(t)(\varphi_s') + \frac{v(t)(\varphi_s) - v(s)(\varphi_s)}{t - s} . $$
The first term is at most $C q_N(\cdot)$ of a function that tends to $0$ in $\mathcal{S}(\mathbb{R}^n)$. The second tends to $v(s)(\varphi_s')$ by continuity, and the third to $v'(s)(\varphi_s)$.
:::

We use the lemma in the same way for each equation. We test $\hat u(t)$ with a function $\varphi_t$ that solves the equation backwards at each frequency. Then the derivative is $0$, and $\hat u(t)$ is determined by the data.

::: check chk:fpde-examples
1. Find the factor of $\hat f(\xi)$ for $u_t = u_{xxx}$ on the line. What is its absolute value?
2. Which factors of the table have the absolute value $1$ for all $\xi$? Which ones tend to $0$ as $|\xi| \to \infty$?
3. Take the transform in $x$ of $u_t = \Delta u - u$, and solve it.
:::
