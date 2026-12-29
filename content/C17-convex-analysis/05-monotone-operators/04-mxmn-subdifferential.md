---
title: Subdifferentials as monotone operators
---

The ramp of @ex:mxmn-ramp is the subdifferential of $f(x) = \frac12 x^2 + \lvert x \rvert$. The rotation of @sec:mxmn-opening is maximally monotone too, and it is the subdifferential of no function. So which maximal operators are subdifferentials, and does $\partial f$ fix $f$? This section shows that $\partial f$ is maximal, that its resolvent is the proximal map of C4, and that $\partial f$ fixes $f$ up to a constant.

## The subdifferential is maximal

We use $\Gamma_0(H)$ from @def:lcvf-gamma-zero, and $\partial f$ from @def:cvsd-subdifferential. On $H$ we identify $H^*$ with $H$ by @thm:hilb-riesz-frechet, so $\partial f \colon H \rightrightarrows H$. For $\lambda > 0$ the proximal map $\operatorname{prox}_{\lambda f}$ and the [[moreau-envelope|Moreau envelope]] $M_{\lambda f}$ are given on $H$ by the formulas of @def:prox-operator and @def:prox-moreau-envelope.

::: theorem thm:mxmn-subdifferential (The subdifferential is maximally monotone) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $f \in \Gamma_0(H)$ and $\lambda > 0$.

1. For each $y \in H$ the function $h(x) = f(x) + \lVert x - y \rVert^2/(2\lambda)$ has exactly one minimizer $p$. A point $p$ is this minimizer if and only if $(y - p)/\lambda \in \partial f(p)$.
2. $\partial f$ is maximally monotone, and $J_{\lambda \partial f} = \operatorname{prox}_{\lambda f}$.
3. $M_{\lambda f}$ is Fréchet differentiable on $H$, with $\nabla M_{\lambda f} = (\partial f)_\lambda = (I - \operatorname{prox}_{\lambda f})/\lambda$.
:::

::: proof
(1) By @thm:lcvf-affine there are $w \in H$ and $c \in \mathbb{R}$ with $f(x) \ge \langle w, x \rangle + c$ for all $x$. So $h(x) \ge c + \langle w, x \rangle + \lVert x - y \rVert^2/(2\lambda)$, which tends to $\infty$ as $\lVert x \rVert \to \infty$. Hence the sublevel sets of $h$ are bounded. The function $h$ lies in $\Gamma_0(H)$, so @cor:lcvf-minimizer gives a minimizer $p$.

Let $p$ be a minimizer, $x \in \operatorname{dom} f$ and $0 < t < 1$. Convexity of $f$ gives
$$ h(p) \le h(p + t(x - p)) \le (1 - t) f(p) + t f(x) + \frac{\lVert p - y \rVert^2 + 2t \langle p - y, x - p \rangle + t^2 \lVert x - p \rVert^2}{2 \lambda} . $$
Subtract $h(p)$, divide by $t$ and let $t \downarrow 0$: $f(x) \ge f(p) + \langle (y - p)/\lambda, x - p \rangle$. For $x \notin \operatorname{dom} f$ this holds too. So $u = (y - p)/\lambda \in \partial f(p)$. Conversely, let $u = (y - p)/\lambda \in \partial f(p)$. For each $x$,
$$ h(x) - h(p) \ge \langle u, x - p \rangle + \frac{\lVert x - y \rVert^2 - \lVert p - y \rVert^2}{2 \lambda} = \frac{\lVert x - p \rVert^2}{2 \lambda} , $$
since $\lVert x - y \rVert^2 - \lVert p - y \rVert^2 = 2 \langle p - y, x - p \rangle + \lVert x - p \rVert^2$. So $p$ is a minimizer, and every other point $x$ has $h(x) > h(p)$.

(2) @sec:mxmn-monotone showed that $\partial f$ is monotone. Part (1) says that $y \in p + \lambda \partial f(p)$ has a solution for each $y$. With $\lambda = 1$ this is $\operatorname{ran}(I + \partial f) = H$, so @thm:mxmn-minty makes $\partial f$ maximal. The solution $p$ is $J_{\lambda \partial f} y$ and also $\operatorname{prox}_{\lambda f} y$.

(3) Let $x, x' \in H$, $p = \operatorname{prox}_{\lambda f} x$ and $g = (x - p)/\lambda$. Then $M_{\lambda f}(x) = f(p) + \lVert p - x \rVert^2/(2\lambda)$ and $M_{\lambda f}(x') \le f(p) + \lVert p - x' \rVert^2/(2\lambda)$. Expand $\lVert p - x' \rVert^2 = \lVert p - x \rVert^2 + 2 \langle x - p, x' - x \rangle + \lVert x' - x \rVert^2$ to get
$$ M_{\lambda f}(x') - M_{\lambda f}(x) - \langle g, x' - x \rangle \le \frac{\lVert x' - x \rVert^2}{2 \lambda} . $$
Let $g' = (x' - p')/\lambda$ with $p' = \operatorname{prox}_{\lambda f} x'$. The same bound with $x$ and $x'$ exchanged gives $M_{\lambda f}(x') - M_{\lambda f}(x) \ge \langle g', x' - x \rangle - \lVert x' - x \rVert^2/(2\lambda)$. Here $g = (\partial f)_\lambda x$ and $g' = (\partial f)_\lambda x'$, so $\langle g' - g, x' - x \rangle \ge 0$ by @prop:mxmn-yosida. Hence
$$ \bigl\lvert M_{\lambda f}(x') - M_{\lambda f}(x) - \langle g, x' - x \rangle \bigr\rvert \le \frac{\lVert x' - x \rVert^2}{2 \lambda} , $$
which is Fréchet differentiability at $x$ with gradient $g$.
:::

For $f(x) = \frac12 x^2 + \lvert x \rvert$, whose subdifferential is the ramp, part (1) asks for $p$ with $y \in (1 + \lambda) p + \lambda \partial \lvert \cdot \rvert (p)$. So $\operatorname{prox}_{\lambda f} y$ is the soft thresholding of $y$ at level $\lambda$, divided by $1 + \lambda$.

## The subdifferential fixes the function

::: corollary cor:mxmn-integration (Integration of subdifferentials) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $f, g \in \Gamma_0(H)$ with $\partial f = \partial g$. Then there is $c \in \mathbb{R}$ with $f = g + c$. In particular $f(x) = +\infty$ exactly when $g(x) = +\infty$.
:::

::: proof
By @thm:mxmn-subdifferential, $\operatorname{prox}_{\lambda f} = J_{\lambda \partial f} = \operatorname{prox}_{\lambda g}$, so $\nabla M_{\lambda f} = \nabla M_{\lambda g}$. Let $\varphi = M_{\lambda f} - M_{\lambda g}$, and fix $x, y$. The real function $t \mapsto \varphi(x + t(y - x))$ has derivative $0$ on $[0, 1]$, so by the mean value theorem $\varphi(y) = \varphi(x)$. Hence $M_{\lambda f} = M_{\lambda g} + c_\lambda$ for a constant $c_\lambda$.

Next we show $M_{\lambda f}(x) \to f(x)$ as $\lambda \downarrow 0$, for every $x$. The value $f(z) + \lVert z - x \rVert^2/(2\lambda)$ grows as $\lambda$ decreases, and $z = x$ gives $M_{\lambda f}(x) \le f(x)$. So the limit $L$ exists in $(-\infty, +\infty]$ and $L \le f(x)$. If $L = +\infty$, then $f(x) = +\infty = L$. Let $L < \infty$, take $w, c$ from @thm:lcvf-affine, and put $p_\lambda = \operatorname{prox}_{\lambda f} x$ and $r_\lambda = \lVert p_\lambda - x \rVert$. Then
$$ L \ge M_{\lambda f}(x) = f(p_\lambda) + \frac{r_\lambda^2}{2 \lambda} \ge c - \lVert w \rVert (\lVert x \rVert + r_\lambda) + \frac{r_\lambda^2}{2 \lambda} . $$
For $\lambda \le 1$ this bounds $r_\lambda$ by some $R$, and then $r_\lambda^2 \le 2 \lambda (L - c + \lVert w \rVert (\lVert x \rVert + R))$. So $p_\lambda \to x$. Lower semicontinuity gives $f(x) \le \liminf f(p_\lambda) \le L$. So $L = f(x)$, and the same holds for $g$.

The domain of the maximal operator $\partial f$ is nonempty. Take $x_0 \in \operatorname{dom} \partial f = \operatorname{dom} \partial g$. Then $f(x_0)$ and $g(x_0)$ are finite, and $c_\lambda = M_{\lambda f}(x_0) - M_{\lambda g}(x_0) \to f(x_0) - g(x_0) = c$. Let $\lambda \downarrow 0$ in $M_{\lambda f}(x) = M_{\lambda g}(x) + c_\lambda$. This gives $f(x) = g(x) + c$ for every $x$, where both sides can be $+\infty$.
:::

Lower semicontinuity cannot be dropped. On $\mathbb{R}$ let $f$ be $0$ on $(0, 1)$ and $+\infty$ elsewhere. Let $g$ be $0$ on $(0, 1)$, $g(0) = 1$, and $+\infty$ elsewhere. Both are proper and convex, and neither is lower semicontinuous. Both have $\partial f(x) = \partial g(x) = \{ 0 \}$ for $x \in (0, 1)$. At $0$, a $u \in \partial g(0)$ would need $0 \ge 1 + u y$ for all $y \in (0, 1)$, which fails as $y \downarrow 0$. So $\partial g(0) = \emptyset = \partial f(0)$, and the two operators are equal. But $f(0) - g(0) = +\infty$, while $f - g = 0$ on $(0, 1)$.

## Banach spaces

Let $X$ be a real Banach space with dual $X^*$ and pairing $\langle x, x^* \rangle$. An operator $T \colon X \rightrightarrows X^*$ is *monotone* when $\langle x - y, x^* - y^* \rangle \ge 0$ for $x^* \in T x$ and $y^* \in T y$. It is *cyclically monotone* when
$$ \langle x_0 - x_1, x_0^* \rangle + \langle x_1 - x_2, x_1^* \rangle + \dots + \langle x_n - x_0, x_n^* \rangle \ge 0 \qquad \text{whenever } x_i^* \in T x_i . $$
Maximal monotone and maximal cyclically monotone mean that no larger graph of the same kind exists. Subdifferentials are cyclically monotone: add the inequalities $f(x_{i+1}) \ge f(x_i) + \langle x_{i+1} - x_i, x_i^* \rangle$ around the cycle. In a Banach space, Minty's theorem is not available in the same form, and the proof of maximality is harder. We state the result without proof.

::: theorem thm:mxmn-rockafellar (Rockafellar's theorems, stated) {lean="none: stated without proof"}
Let $X$ be a real Banach space, and let $f$ be a proper, convex and lower semicontinuous function on $X$.

1. $\partial f$ is a maximal monotone operator from $X$ to $X^*$.
2. An operator $T \colon X \rightrightarrows X^*$ equals $\partial f$ for some proper, convex and lower semicontinuous $f$ if and only if $T$ is maximal cyclically monotone. Then $T$ determines $f$ up to an additive constant.

This is stated from Rockafellar [@rockafellar1970b, Theorems A and B], and it is not proved here.
:::

The paper explains that the proofs in an earlier paper had a gap, and it gives complete proofs.

## Linear operators

::: proposition prop:mxmn-linear (Monotone matrices) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $M$ be a real $n \times n$ matrix with $\langle M x, x \rangle \ge 0$ for all $x \in \mathbb{R}^n$.

1. $M$ is maximally monotone.
2. $M = \partial f$ for some $f \in \Gamma_0(\mathbb{R}^n)$ if and only if $M$ is symmetric. Then $f(x) = f(0) + \frac12 \langle M x, x \rangle$.
:::

::: proof
(1) As $M$ is linear, $\langle M x - M y, x - y \rangle = \langle M(x - y), x - y \rangle \ge 0$. So $M$ is monotone. If $(I + M) x = 0$, then $0 = \lVert x \rVert^2 + \langle M x, x \rangle \ge \lVert x \rVert^2$, so $x = 0$. Hence $I + M$ is invertible, its range is $\mathbb{R}^n$, and @thm:mxmn-minty applies.

(2) Let $M$ be symmetric and $f(x) = \frac12 \langle M x, x \rangle$. Symmetry gives $f(y) - f(x) - \langle M x, y - x \rangle = \frac12 \langle M(y - x), y - x \rangle \ge 0$. So $f$ is convex, and $M x \in \partial f(x)$ for each $x$. The monotone graph of $\partial f$ contains the maximal graph of $M$, so the two are equal.

Conversely, let $M = \partial f$ with $f \in \Gamma_0(\mathbb{R}^n)$. Then $\operatorname{dom} \partial f = \mathbb{R}^n$, so $f$ is finite. Fix $x$, put $\varphi(t) = f(t x)$ and $q = \langle M x, x \rangle$. The subgradient inequality at $t x$ and at $s x$ gives, for $s > t$,
$$ (s - t) t q \le \varphi(s) - \varphi(t) \le (s - t) s q . $$
Split $[0, 1]$ into $N$ equal pieces and add: $q \sum_{k = 0}^{N - 1} k/N^2 \le \varphi(1) - \varphi(0) \le q \sum_{k = 1}^{N} k / N^2$. As $N \to \infty$ both sums tend to $q/2$. So $f(x) = f(0) + \frac12 \langle M x, x \rangle = f(0) + \frac12 \langle M_s x, x \rangle$ with $M_s = \frac12 (M + M^{\mathsf T})$. By the first half, $\partial f(x) = \{ M_s x \}$. Hence $M x = M_s x$ for all $x$, and $M = M^{\mathsf T}$.
:::

The rotation $A(x_1, x_2) = (-x_2, x_1)$ is monotone, maximal and not symmetric. So it is the subdifferential of no function in $\Gamma_0(\mathbb{R}^2)$. It is not cyclically monotone either: the cycle $x_0 = (1, 0)$, $x_1 = (0, 1)$, $x_2 = (-1, 0)$ gives the sum $-1 - 1 + 0 = -2 < 0$.

::: check chk:mxmn-subdifferential
1. Compute $M_{\lambda f}$ for $f = \lvert \cdot \rvert$ on $\mathbb{R}$. Check that its derivative is $A_\lambda$ of @ex:mxmn-yosida-sign.
2. Is the matrix with rows $(1, 1)$ and $(0, 1)$ monotone? Is it a subdifferential?
3. Let $C, D$ be nonempty, closed and convex with $N_C = N_D$. What does @cor:mxmn-integration give?
:::
