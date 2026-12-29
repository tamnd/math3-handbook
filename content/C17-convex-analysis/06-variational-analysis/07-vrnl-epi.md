---
title: Epi-convergence
---

Let $f_k(x) = x^2 - \max(0, 1 - k^2 \lvert x - 1/k \rvert)$ on $\mathbb{R}$. The second term digs a well of depth $1$ and width $2/k^2$ at $1/k$. For fixed $x$ the well moves away from $x$, so $f_k(x) \to x^2$ for every $x$, and the minimum of the pointwise limit is $0$. But for $k \ge 2$ we have $\min f_k = 1/k^2 - 1 \to -1$, attained at $1/k \to 0$. The pointwise limit forgets the wells. The right notion of limit for minimization keeps them: it gives the value $-1$ at $0$ (@fig:vrnl-epi).

In this section all functions map $\mathbb{R}^n$ to $(-\infty, +\infty]$, and $\Gamma_0 = \Gamma_0(\mathbb{R}^n)$ is the class of @def:lcvf-gamma-zero.

## The definition

::: definition def:vrnl-epi-convergence (Epi-convergence) {lean="none: Mathlib has no epi-convergence of functions"}
The functions $f_k$ epi-converge to $f$, written $f_k \xrightarrow{e} f$, if for each $x \in \mathbb{R}^n$:

1. $f(x) \le \liminf_k f_k(x_k)$ for every sequence $x_k \to x$;
2. some sequence $x_k \to x$ has $\limsup_k f_k(x_k) \le f(x)$.
:::

This is **epi-convergence**. The sequence in part 2 is a recovery sequence, and by part 1 it has $f_k(x_k) \to f(x)$. Part 1 also holds along subsequences: if $x_{k_j} \to x$, put $x_k = x$ for the other $k$, and the lower limit over all $k$ is at most the lower limit over the $k_j$.

For the wells, let $f(x) = x^2$ for $x \ne 0$ and $f(0) = -1$. If $x_k \to x \ne 0$, then $x_k$ misses the wells for large $k$ and $f_k(x_k) = x_k^2 \to x^2$. If $x_k \to 0$, then $f_k(x_k) \ge x_k^2 - 1 \to -1$. The sequence $x_k = 1/k$ has $f_k(x_k) = 1/k^2 - 1 \to -1$. So $f_k \xrightarrow{e} f$, and $\min f = -1$ is the limit of $\min f_k$.

::: figure fig:vrnl-epi {fig=c17-vrnl-epi width=0.8}
The functions $f_k(x) = x^2 - \max(0, 1 - k^2 \lvert x - 1/k \rvert)$ for $k = 2$ and $k = 4$, and their pointwise limit $x^2$ (dashed). The thin curve is $f_2$, and the thick one is $f_4$. The wells move to $0$ and become thinner. The pointwise limit has the value $0$ at $0$ (open circle). The epi-limit has the value $-1$ there (dot), the limit of the minima.
:::

## Minima

::: theorem thm:vrnl-minima (Convergence of minima) {lean="none: Mathlib has no epi-convergence of functions"}
Let $f_k \xrightarrow{e} f$ with $f$ proper. Let $\phi \colon [0, \infty) \to \mathbb{R}$ be nondecreasing with $\phi(t) \to \infty$ as $t \to \infty$, and let $f_k(x) \ge \phi(\lVert x \rVert)$ for all $k$ and $x$.

1. $\inf f_k \to \inf f$, and $\inf f$ is finite and attained.
2. Let $\varepsilon_k \downarrow 0$ and $f_k(x_k) \le \inf f_k + \varepsilon_k$ for large $k$. Then $(x_k)$ is bounded, and each of its limit points minimizes $f$.
3. If $f$ has exactly one minimizer $\bar x$, then $x_k \to \bar x$ in part 2.
:::

::: proof
Put $m_k = \inf f_k$ and $m = \inf f < +\infty$. For $u$ with $f(u) < \infty$, a recovery sequence $u_k$ gives $m_k \le f_k(u_k) \to f(u)$, so $\limsup m_k \le m$. Also $m_k \ge \phi(0)$, so $m_k$ is finite for large $k$. So points $x_k$ as in part 2 exist for every choice of $\varepsilon_k$.

For part 2, $\phi(\lVert x_k \rVert) \le m_k + \varepsilon_k$ is bounded above for large $k$, and $\phi(t) \to \infty$, so $(x_k)$ is bounded. If $x_{k_j} \to \tilde x$, part 1 of @def:vrnl-epi-convergence along the subsequence gives
$$ f(\tilde x) \le \liminf_j f_{k_j}(x_{k_j}) \le \liminf_j (m_{k_j} + \varepsilon_{k_j}) = \liminf_j m_{k_j} \le \limsup_k m_k \le m . $$
So $f(\tilde x) = m$, which is finite since $f$ is proper, and $\tilde x$ minimizes $f$.

For part 1, choose $x_k$ with $f_k(x_k) \le m_k + 1/k$ for large $k$. By part 2 this sequence is bounded. Take a subsequence with $m_{k_j} \to \liminf m_k$, and a further subsequence on which $x_{k_j} \to \tilde x$. The same chain, with the first three terms for this subsequence, gives $m \le f(\tilde x) \le \liminf_j m_{k_j} = \liminf m_k$, and $\tilde x$ minimizes $f$. With $\limsup m_k \le m$ this gives $m_k \to m$. Part 3 holds since a bounded sequence whose only limit point is $\bar x$ converges to $\bar x$.
:::

The hypothesis with $\phi$ keeps the minimizers in a bounded set. Without it the minima can escape. Let $f_k(x) = \min(x^2, (x - k)^2 - 1)$. If $x_k \to x$, then $(x_k - k)^2 - 1 > x_k^2$ for large $k$, so $f_k(x_k) = x_k^2 \to x^2$. Thus $f_k \xrightarrow{e} x^2$, but $\inf f_k = -1$ at $x = k$, while $\inf x^2 = 0$.

## Envelopes and conjugates

For convex functions, epi-convergence is pointwise convergence of the [[moreau-envelope|Moreau envelopes]] $M_{\lambda f}$ of @def:prox-moreau-envelope. We need two lemmas.

::: lemma lem:vrnl-minorant (A common minorant) {lean="none: Mathlib has no epi-convergence of functions"}
Let $f_k, f \in \Gamma_0$ with $f_k \xrightarrow{e} f$. Then there are $\alpha, \beta \ge 0$ and $k_0$ with $f_k(u) \ge -\alpha \lVert u \rVert - \beta$ for all $u$ and all $k \ge k_0$.
:::

::: proof
Fix $x_0$ with $f(x_0) < \infty$ and a recovery sequence $x_k \to x_0$. First, some $c$ has $f_k \ge c$ on $\overline{B}(x_0, 2)$ for all $k$. Each $f_k$ is lower semicontinuous and finite or $+\infty$, so it is bounded below on this compact ball. If no $c$ works, there are $u_j$ in the ball and indices $k_j \to \infty$ with $f_{k_j}(u_j) < -j$. A subsequence has $u_j \to u$, and part 1 of @def:vrnl-epi-convergence along it gives $f(u) = -\infty$, which is false.

Choose $k_0$ with $\lVert x_k - x_0 \rVert \le 1$ and $f_k(x_k) \le M = f(x_0) + 1$ for $k \ge k_0$. Let $k \ge k_0$ and $t = \lVert u - x_k \rVert \ge 1$. The point $s = x_k + (u - x_k)/t$ lies in $\overline{B}(x_0, 2)$, and $s = (1 - 1/t) x_k + (1/t) u$. Convexity gives $f_k(s) \le (1 - 1/t) f_k(x_k) + (1/t) f_k(u)$, so
$$ f_k(u) \ge t f_k(s) - (t - 1) f_k(x_k) \ge - t (\lvert c \rvert + \lvert M \rvert) \ge - (\lvert c \rvert + \lvert M \rvert)(\lVert u \rVert + \lVert x_0 \rVert + 1) . $$
For $t < 1$ we have $f_k(u) \ge c$. So $\alpha = \lvert c \rvert + \lvert M \rvert$ and $\beta = \alpha (\lVert x_0 \rVert + 1) + \lvert c \rvert$ work.
:::

::: lemma lem:vrnl-envelope-limit (Envelopes increase to the function) {lean="none: Mathlib has no Moreau envelope of a convex function"}
Let $f \in \Gamma_0$ and $x \in \mathbb{R}^n$. Then $M_{\lambda f}(x)$ increases to $f(x)$ as $\lambda \downarrow 0$.
:::

::: proof
For fixed $u$ the value $f(u) + \lVert u - x \rVert^2 / (2 \lambda)$ increases as $\lambda$ decreases, and $u = x$ gives $M_{\lambda f}(x) \le f(x)$. Let $s$ be the limit as $\lambda \downarrow 0$. If $s = \infty$ we are done, so let $s < \infty$. By @thm:lcvf-fenchel-moreau, $f = f^{**}$, so $f^*$ is not $+\infty$ everywhere, and some $a, b$ give $f(u) \ge \langle a, u \rangle + b$ for all $u$. Let $\lambda_j \downarrow 0$ and $p_j = \operatorname{prox}_{\lambda_j f}(x)$. Then
$$ \frac{\lVert p_j - x \rVert^2}{2 \lambda_j} \le s - b - \langle a, p_j \rangle \le s - b + \lVert a \rVert (\lVert x \rVert + \lVert p_j - x \rVert) . $$
As $\lambda_j \to 0$ this forces $p_j \to x$. Lower semicontinuity gives $f(x) \le \liminf f(p_j) \le \liminf M_{\lambda_j f}(x) = s$.
:::

::: theorem thm:vrnl-envelopes (Epi-convergence and envelopes) {lean="none: Mathlib has no epi-convergence of functions"}
Let $f_k, f \in \Gamma_0$. Then $f_k \xrightarrow{e} f$ if and only if $M_{\lambda f_k}(x) \to M_{\lambda f}(x)$ for every $\lambda > 0$ and every $x$.
:::

::: proof
Let $f_k \xrightarrow{e} f$, and fix $\lambda$ and $x$. For each $u$ a recovery sequence $u_k$ gives $M_{\lambda f_k}(x) \le f_k(u_k) + \lVert u_k - x \rVert^2/(2 \lambda) \to f(u) + \lVert u - x \rVert^2/(2 \lambda)$. The infimum over $u$ gives $\limsup_k M_{\lambda f_k}(x) \le M_{\lambda f}(x) < \infty$. Let $p_k = \operatorname{prox}_{\lambda f_k}(x)$. By @lem:vrnl-minorant, for $k \ge k_0$,
$$ M_{\lambda f_k}(x) = f_k(p_k) + \frac{\lVert p_k - x \rVert^2}{2 \lambda} \ge - \alpha \lVert p_k \rVert - \beta + \frac{\lVert p_k - x \rVert^2}{2 \lambda} , $$
so $(p_k)$ is bounded. Take a subsequence on which $M_{\lambda f_k}(x)$ tends to its lower limit and $p_k \to p$. Part 1 of @def:vrnl-epi-convergence gives $\liminf_k M_{\lambda f_k}(x) \ge f(p) + \lVert p - x \rVert^2 / (2 \lambda) \ge M_{\lambda f}(x)$.

Conversely, let the envelopes converge. Let $x_k \to x$. For each $\lambda$, $M_{\lambda f_k}(x) \le f_k(x_k) + \lVert x_k - x \rVert^2/(2 \lambda)$, so $\liminf_k f_k(x_k) \ge M_{\lambda f}(x)$. By @lem:vrnl-envelope-limit, $\liminf_k f_k(x_k) \ge f(x)$.

For part 2 let $f(x) < \infty$; otherwise $x_k = x$ works. Put $p_k^\lambda = \operatorname{prox}_{\lambda f_k}(x)$. Then $f_k(p_k^\lambda) \le M_{\lambda f_k}(x)$, and the point $p_k^\lambda$ in the envelope with $2 \lambda$ gives
$$ M_{2 \lambda f_k}(x) \le f_k(p_k^\lambda) + \frac{\lVert p_k^\lambda - x \rVert^2}{4 \lambda} = M_{\lambda f_k}(x) - \frac{\lVert p_k^\lambda - x \rVert^2}{4 \lambda} . $$
As $k \to \infty$, $\limsup_k f_k(p_k^\lambda) \le M_{\lambda f}(x) \le f(x)$ and $\limsup_k \lVert p_k^\lambda - x \rVert^2 \le 4 \lambda (f(x) - M_{2 \lambda f}(x))$. The last bound tends to $0$ as $\lambda \downarrow 0$, by @lem:vrnl-envelope-limit. Put $\lambda_j = 1/j$ and choose $K_1 < K_2 < \cdots$ with $f_k(p_k^{\lambda_j}) \le f(x) + 1/j$ and $\lVert p_k^{\lambda_j} - x \rVert^2 \le 4 \lambda_j (f(x) - M_{2 \lambda_j f}(x)) + 1/j$ for $k \ge K_j$. Put $x_k = p_k^{\lambda_j}$ for $K_j \le k < K_{j+1}$, and $x_k = x$ for $k < K_1$. Then $x_k \to x$ and $\limsup_k f_k(x_k) \le f(x)$.
:::

The envelopes of a function and of its conjugate are tied by an identity. Let $f \in \Gamma_0$ and $\lambda > 0$. By @thm:lcvf-inf-conv-conjugate the envelope $M_{\lambda f} = f \mathbin{\square} \frac{1}{2 \lambda} \lVert \cdot \rVert^2$ has the conjugate $f^* + \frac{\lambda}{2} \lVert \cdot \rVert^2$. It is finite and convex, hence continuous, so @thm:lcvf-fenchel-moreau gives $M_{\lambda f} = (f^* + \frac{\lambda}{2} \lVert \cdot \rVert^2)^*$. With $\langle x, y \rangle - \frac{\lambda}{2} \lVert y \rVert^2 = \frac{1}{2 \lambda} \lVert x \rVert^2 - \frac{\lambda}{2} \lVert y - x/\lambda \rVert^2$ this reads
$$ M_{\lambda f}(x) + M_{\lambda^{-1} f^*}(x / \lambda) = \frac{\lVert x \rVert^2}{2 \lambda} . $$ {#eq:vrnl-moreau-identity}
For $\lambda = 1$ the gradients of the two envelopes give the decomposition $x = \operatorname{prox}_f(x) + \operatorname{prox}_{f^*}(x)$ of @prop:prox-moreau-decomposition.

::: corollary cor:vrnl-wijsman (Wijsman's theorem) {lean="none: Mathlib has no epi-convergence of functions"}
Let $f_k, f \in \Gamma_0$. Then $f_k \xrightarrow{e} f$ if and only if $f_k^* \xrightarrow{e} f^*$.
:::

::: proof
By @thm:lcvf-fenchel-moreau the conjugates lie in $\Gamma_0$. By @eq:vrnl-moreau-identity, $M_{\lambda f_k}(x) \to M_{\lambda f}(x)$ for all $x$ exactly when $M_{\mu f_k^*}(z) \to M_{\mu f^*}(z)$ for all $z$, with $\mu = 1/\lambda$ and $z = x/\lambda$. As $\lambda$ runs over $(0, \infty)$, so does $\mu$. Now apply @thm:vrnl-envelopes on both sides.
:::

Burke and Hoheisel report that epi-convergence of convex functions goes back to R. A. Wijsman, who called it infimal convergence, and they credit the corollary to him [@burkehoheisel2013].

## Examples

Let $f_k(x) = k \lvert x \rvert$ on $\mathbb{R}$. Then $f_k \xrightarrow{e} \iota_{\{ 0 \}}$: for $x_k \to x \ne 0$ the values tend to $\infty$, and $x_k = 0$ recovers $0$. The conjugates are $f_k^* = \iota_{[-k, k]}$, which converge to $0 = \iota_{\{ 0 \}}^*$ at each point and also epi-converge. The envelopes are Huber functions: $M_{\lambda f_k}(v) = v^2/(2 \lambda)$ for $\lvert v \rvert \le \lambda k$ and $k \lvert v \rvert - \lambda k^2 / 2$ otherwise, by @prop:prox-huber. They tend to $v^2/(2 \lambda) = M_{\lambda \iota_{\{ 0 \}}}(v)$.

Let $f_k(x) = \lvert x \rvert / k$. Then $f_k \to 0$ pointwise and epi, and the conjugates $\iota_{[-1/k, 1/k]}$ epi-converge to $\iota_{\{ 0 \}} = 0^*$. Here the roles are reversed.

Let $f_k(x) = k \lvert x - 1/k \rvert$. At $0$ the values are $1$, and at $x \ne 0$ they tend to $\infty$, so the pointwise limit is $1 + \iota_{\{ 0 \}}$. The recovery sequence $x_k = 1/k$ gives $f_k(x_k) = 0$, and the epi-limit is $\iota_{\{ 0 \}}$. The conjugates are $f_k^*(y) = y/k + \iota_{[-k, k]}(y)$, which tend to $0 = \iota_{\{ 0 \}}^*$, as @cor:vrnl-wijsman predicts. The pointwise limit has the conjugate $-1$, so the pointwise limit does not commute with conjugation.

Wijsman's theorem needs convexity. Let $f(x) = \min((x - 1)^2, (x + 1)^2)$, and let $g$ be $0$ on $[-1, 1]$ and $(\lvert x \rvert - 1)^2$ outside. By @cor:lcvf-closed-hull, $g = f^{**}$, so $g^* = f^{***} = f^*$. The constant sequence $f_k = f$ has $f_k^* \xrightarrow{e} g^*$, but $f_k \xrightarrow{e} f \ne g$.

::: check chk:vrnl-epi
1. Find the epi-limit of $f_k(x) = (x - k)^2$ on $\mathbb{R}$. Is it proper?
2. Let $f_k(x) = x^2 + \sin(k x)$. Find the pointwise limit, if it exists, and the epi-limit.
3. Check @eq:vrnl-moreau-identity for $f = \iota_{\{ 0 \}}$ on $\mathbb{R}$.
:::
