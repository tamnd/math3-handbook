---
title: Smoothness and decay
---

The square wave has a jump and coefficients of size $1/n$. The triangle wave is continuous with two corners, and its coefficients have the size $1/n^2$. This section explains the pattern: each derivative of $f$ gains one power of $n$ in the decay of $\hat f(n)$.

## Derivatives

We call a continuous function $f$ on $\mathbb{T}$ piecewise $C^1$ when there are points $-\pi = t_0 < t_1 < \dots < t_m = \pi$ such that on each $[t_{j-1}, t_j]$ the function $f$ agrees with a $C^1$ function. Then $f'$ exists except at the points $t_j$, and it is bounded and integrable.

::: proposition prop:fser-derivative (Coefficients of a derivative)
Let $f$ be continuous on $\mathbb{T}$ and piecewise $C^1$. Then $\widehat{f'}(n) = i n \hat f(n)$ for all $n \in \mathbb{Z}$.
:::

::: proof
On each piece, integrate by parts (@thm:integration-by-parts):
$$ \int_{t_{j-1}}^{t_j} f'(\theta) e^{-i n \theta} \, d\theta = \Big[ f(\theta) e^{-i n \theta} \Big]_{t_{j-1}}^{t_j} + i n \int_{t_{j-1}}^{t_j} f(\theta) e^{-i n \theta} \, d\theta . $$
Add over $j$. Since $f$ is continuous, the boundary terms telescope to $f(\pi) e^{-i n \pi} - f(-\pi) e^{i n \pi}$. This is $0$, since $e^{-i n \pi} = e^{i n \pi}$ and $f(\pi) = f(-\pi)$. Divide by $2\pi$.
:::

::: pitfall
The rule needs continuity on $\mathbb{T}$, not only on $(-\pi, \pi)$. The sawtooth has $f' = 1$ on $(-\pi, \pi)$, so $\widehat{f'}(n) = 0$ for $n \ne 0$. But $i n \hat f(n) = i n (-1)^n i / n = (-1)^{n+1}$. The rule fails because the sawtooth jumps at $\pi$, so the boundary terms of the proof do not cancel.
:::

Repeating the rule gives the decay of the coefficients of a smooth function.

::: proposition prop:fser-decay (Smoothness gives decay)
Let $k \ge 1$, and let $f \in C^{k-1}(\mathbb{T})$ with $f^{(k-1)}$ piecewise $C^1$. Then $\widehat{f^{(k)}}(n) = (i n)^k \hat f(n)$, and for $n \ne 0$
$$ |\hat f(n)| \le \frac{\lVert f^{(k)} \rVert_1}{|n|^k} . $$ {#eq:fser-decay}
Moreover $\sum_n |n|^{2k} |\hat f(n)|^2 \le \lVert f^{(k)} \rVert_2^2$, so $|n|^k \hat f(n) \to 0$ as $|n| \to \infty$.
:::

::: proof
For $j < k - 1$ the function $f^{(j)}$ is $C^1$ on $\mathbb{T}$, so @prop:fser-derivative gives $\widehat{f^{(j+1)}}(n) = i n \widehat{f^{(j)}}(n)$. For $j = k - 1$ it applies too, since $f^{(k-1)}$ is continuous on $\mathbb{T}$ and piecewise $C^1$. So $\widehat{f^{(k)}}(n) = (i n)^k \hat f(n)$, and @eq:fser-coefficient-bound gives @eq:fser-decay. The function $f^{(k)}$ is bounded, so it lies in $L^2(\mathbb{T})$. Bessel's inequality (@prop:hilb-bessel) for the orthonormal system $(e_n)$ gives $\sum |n|^{2k} |\hat f(n)|^2 = \sum |\widehat{f^{(k)}}(n)|^2 \le \lVert f^{(k)} \rVert_2^2$. The terms of a convergent series tend to $0$.
:::

The triangle wave is continuous and piecewise $C^1$, with the derivative equal to the square wave on $(-\pi, 0)$ and $(0, \pi)$. The rule gives $i n \cdot (-2)/(\pi n^2) = 2/(\pi i n)$ for odd $n$, the coefficient of the square wave of @ex:fser-three-waves.

## Jumps

A function with jumps is not continuous on $\mathbb{T}$, and the derivative rule picks up a term at each jump.

::: example ex:fser-jumps (The coefficients of a function with jumps)
Let $-\pi < t_1 < \dots < t_m = \pi$, and let $f$ on $\mathbb{T}$ agree on each open arc $(t_{j-1}, t_j)$ with a function that is $C^1$ on the closed arc, where $t_0 = -\pi$. Let $J_j = f(t_j^+) - f(t_j^-)$ be the jump at $t_j$, where at $t_m = \pi$ the value $f(\pi^+)$ means $f(-\pi^+)$. Integrating by parts on each arc, as in the proof of @prop:fser-derivative, now leaves boundary terms. At $t_j$ they combine to $J_j e^{-i n t_j} / (i n)$, and for $n \ne 0$
$$ 2\pi \hat f(n) = \frac{1}{i n} \Big( \sum_{j = 1}^{m} J_j e^{-i n t_j} + \int_{-\pi}^{\pi} f'(\theta) e^{-i n \theta} \, d\theta \Big) . $$ {#eq:fser-jumps}
For the square wave, $J = 2$ at $0$ and $J = -2$ at $\pi$, and $f' = 0$. So $2\pi \hat f(n) = (2 - 2 (-1)^n)/(i n)$, as before. For the sawtooth, $J = -2\pi$ at $\pi$ and $f' = 1$, whose integral against $e^{-i n \theta}$ is $0$. So $2\pi \hat f(n) = -2\pi (-1)^n / (i n)$, and $\hat f(n) = (-1)^n i / n$.
:::

By the Riemann-Lebesgue lemma of the next section, the integral in @eq:fser-jumps tends to $0$. So a single jump $J \ne 0$ gives $|n \hat f(n)| \to |J| / 2\pi$, and the coefficients are of exact order $1/n$. @fig:fser-coefficients compares the three rates: a jump, a corner, and a function with derivatives of all orders.

::: figure fig:fser-coefficients {fig=n8-fser-coefficients width=0.6}
The sizes $|\hat f(n)|$ on logarithmic scales. The square wave has $2/(\pi n)$ for odd $n$ (filled dots, slope $-1$). The triangle wave has $2/(\pi n^2)$ for odd $n$ (hollow dots, slope $-2$). The smooth function $e^{\cos \theta}$ has the coefficients $0.565$, $0.136$, $0.0222$, $0.00274$, $0.000271$ and $0.0000225$ for $n = 1, \dots, 6$, below every line of fixed slope.
:::

The coefficients of $e^{\cos \theta}$ come from the product $e^{e^{i\theta}/2} e^{e^{-i\theta}/2}$ of two exponential series. The coefficient of $e^{i n \theta}$ for $n \ge 0$ is $\sum_{m \ge 0} 2^{-(2m + n)} / (m! \, (m + n)!)$, and by @eq:fser-decay it is smaller than every power $|n|^{-k}$ times a constant.

## Bounded variation

The bound @eq:fser-decay with $k = 1$ needs a continuous function. Functions of [[bounded-variation|bounded variation]] (@def:bv-bounded-variation) may jump, and they still have coefficients of order $1/n$.

::: proposition prop:fser-bounded-variation (Coefficients of a function of bounded variation)
Let $f$ have bounded variation $V$ on $[-\pi, \pi]$. Then for $n \ne 0$
$$ |\hat f(n)| \le \frac{V}{\pi |n|} . $$ {#eq:fser-bv}
:::

::: proof
By @thm:bv-jordan, $f$ is the difference of two increasing functions, so it is bounded and integrable. Let $K \ge 1$, $\theta_k = -\pi + 2\pi k / K$ and $E(\theta) = e^{-i n \theta} / (-i n)$, so $E' = e^{-i n \theta}$, $|E| = 1/|n|$ and $E(\pi) = E(-\pi)$. Write $f_k = f(\theta_k)$ and $E_k = E(\theta_k)$. The Riemann sum $R = \sum_{k = 1}^{K} f_k (E_k - E_{k-1})$ is, by summation by parts,
$$ R = (f_K - f_1) E_K - \sum_{k = 1}^{K - 1} (f_{k+1} - f_k) E_k , $$
using $E_0 = E_K$. So $|R| \le V/|n| + V/|n|$. On $[\theta_{k-1}, \theta_k]$ the difference $|f(\theta) - f_k|$ is at most the variation $V_k$ of $f$ there, so
$$ \Big| \int_{-\pi}^{\pi} f(\theta) e^{-i n \theta} \, d\theta - R \Big| \le \sum_{k = 1}^{K} \frac{2\pi}{K} V_k \le \frac{2\pi V}{K} . $$
Let $K \to \infty$: $2\pi |\hat f(n)| \le 2V/|n|$.
:::

The bound is sharp. On $[-\pi, \pi]$ take $f = -1$ on $[-\pi, 0)$, $f(0) = 0$ and $f = 1$ on $(0, \pi]$. Its variation is $V = 2$, and it has the coefficients of the square wave, so $|\hat f(n)| = 2/(\pi n) = V/(\pi n)$ for odd $n$. @exr:fser-bv-proof sharpens the bound for a function on the circle, counting the jump at $\pi$.

::: check chk:fser-decay
1. Let $f(\theta) = \theta (\pi^2 - \theta^2)$ on $[-\pi, \pi]$. Show that $f$ is $C^1$ on $\mathbb{T}$, and use $f'' = -6\theta$ to find $\hat f(n)$ for $n \ne 0$.
2. Can $1/(1 + n^2)$ be the coefficients of a $C^2$ function on $\mathbb{T}$?
3. Compare the bound @eq:fser-bv for the triangle wave with its true coefficients.
:::
