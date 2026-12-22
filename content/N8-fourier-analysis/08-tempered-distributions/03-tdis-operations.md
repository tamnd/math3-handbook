---
title: Operations
---

What is the derivative of the sign function? For a differentiable function $g$ of polynomial growth with $g'$ of the same kind, integration by parts gives $\int g' \varphi = -\int g \varphi'$. The right side needs no derivative of $g$. For $g = \operatorname{sgn}$ it is
$$ -\int_0^\infty \varphi'(x) \, dx + \int_{-\infty}^0 \varphi'(x) \, dx = 2 \varphi(0) . $$ {#eq:tdis-sign-derivative}
So the derivative of $\operatorname{sgn}$ should be $2\delta$. All operations on $\mathcal{S}'(\mathbb{R}^n)$ come from this pattern.

## Moving the operation to the test function

Let $A : \mathcal{S}(\mathbb{R}^n) \to \mathcal{S}(\mathbb{R}^n)$ be linear, and suppose that for each $N$ there are $C$ and $M$ with $q_N(A\varphi) \le C q_M(\varphi)$ for all $\varphi$. If $T$ is tempered with the bound $|T(\varphi)| \le C' q_N(\varphi)$, then $|T(A \varphi)| \le C C' q_M(\varphi)$. So $\varphi \mapsto T(A\varphi)$ is again tempered. We use four maps $A$.

::: proposition prop:tdis-operations (Derivatives, products, translations, linear maps) {lean="none: Mathlib has derivatives and products with functions of temperate growth, but not translations and linear changes of variables of tempered distributions"}
Let $T \in \mathcal{S}'(\mathbb{R}^n)$, let $\beta$ be a multi-index, $g$ a function of temperate growth, $h \in \mathbb{R}^n$, and $B$ an invertible real $n \times n$ matrix. The following are tempered distributions.

1. The derivative $\partial^\beta T$, with $(\partial^\beta T)(\varphi) = (-1)^{|\beta|} \, T(\partial^\beta \varphi)$.
2. The product $g T$, with $(g T)(\varphi) = T(g \varphi)$.
3. The translate $T(\cdot - h)$, which maps $\varphi$ to $T(\varphi(\cdot + h))$.
4. The composition $T(B \, \cdot)$, which maps $\varphi$ to $|\det B|^{-1} \, T(\varphi(B^{-1} \, \cdot))$.

If $T$ is a function $f$ as in part 1 of @prop:tdis-examples, parts 2 to 4 give the functions $gf$, $f(x - h)$ and $f(Bx)$. If $f$ is $C^1$, and $f$ and $\partial_j f$ are bounded by polynomials, part 1 gives the function $\partial_j f$. Moreover $\partial_j (g T) = (\partial_j g) \, T + g \, \partial_j T$.
:::

::: proof
We check the bound for each $A$. For $\partial^\beta$, $q_N(\partial^\beta \varphi) \le q_{N + |\beta|}(\varphi)$. For the product, the Leibniz rule and @eq:tdis-temperate bound $|x^\alpha \partial^\beta(g \varphi)|$ by a finite sum of terms $C (1 + |x|^2)^{m + |\alpha|} |\partial^\gamma \varphi|$ with $\gamma \le \beta$, and @eq:tdis-weight bounds these by $C' q_M(\varphi)$. For the translation, $x^\alpha = ((x + h) - h)^\alpha$ is a polynomial in $x + h$. So the seminorms of $\varphi(\cdot + h)$ are bounded by those of $\varphi$. For $B$, the chain rule and $|x| \le \lVert B \rVert \, |B^{-1} x|$ give the bound.

If $T = f$ is a function, part 2 is @eq:tdis-function, and parts 3 and 4 are changes of variables. In part 1, $\int \partial_j (f \varphi) \, dx = 0$, because $f \varphi$ and its derivative in $x_j$ are integrable. This gives $-\int f \, \partial_j \varphi = \int (\partial_j f) \, \varphi$. Finally, $(\partial_j (gT))(\varphi) = -T(g \, \partial_j \varphi) = -T(\partial_j(g \varphi)) + T((\partial_j g) \varphi)$, which is the product rule.
:::

On $C_c^\infty(\mathbb{R}^n)$ the derivative is that of @def:lcvx-derivative. By @eq:tdis-sign-derivative, $\operatorname{sgn}' = 2\delta$ in $\mathcal{S}'(\mathbb{R})$. Here are four products on $\mathbb{R}$:
$$ x \, \delta = 0 , \qquad x \, \delta' = -\delta , \qquad x \operatorname{pv} \tfrac1x = 1 , \qquad g \, \delta_a = g(a) \, \delta_a . $$ {#eq:tdis-products}
For the second, $(x \delta')(\varphi) = -(x\varphi)'(0) = -\varphi(0)$. For the third, $\operatorname{pv} \frac1x$ at $x \varphi$ is $\int_0^\infty (\varphi(x) + \varphi(-x)) \, dx = \int \varphi$.

Only functions of temperate growth may multiply. If there were an associative and commutative product with the rules @eq:tdis-products, then $(\delta \cdot x) \cdot \operatorname{pv} \frac1x = 0$, while $\delta \cdot (x \cdot \operatorname{pv} \frac1x) = \delta$.

## Convolution with a Schwartz function

For a function $f$ and $\varphi \in \mathcal{S}(\mathbb{R}^n)$ the convolution is $\int f(y) \varphi(x - y) \, dy$, the value of $f$ at the test function $y \mapsto \varphi(x - y)$. For $T \in \mathcal{S}'(\mathbb{R}^n)$ we define, as in N7,
$$ (T * \varphi)(x) = T\big( \varphi(x - \cdot) \big) , \qquad x \in \mathbb{R}^n . $$ {#eq:tdis-convolution}
For example $\delta_a * \varphi = \varphi(\cdot - a)$. We write $\tilde \varphi(y) = \varphi(-y)$.

::: proposition prop:tdis-convolution-smooth (Convolution is smooth) {lean="none: Mathlib has no convolution of a tempered distribution with a Schwartz function"}
Let $T \in \mathcal{S}'(\mathbb{R}^n)$ and $\varphi \in \mathcal{S}(\mathbb{R}^n)$.

1. The function $T * \varphi$ has derivatives of all orders and is of temperate growth. For each $\beta$, $\partial^\beta (T * \varphi) = T * \partial^\beta \varphi = (\partial^\beta T) * \varphi$.
2. As a tempered distribution, $(T * \varphi)(\psi) = T(\tilde \varphi * \psi)$ for all $\psi \in \mathcal{S}(\mathbb{R}^n)$.
:::

::: proof
Part 1. Let $|T(\theta)| \le C q_N(\theta)$ for $\theta \in \mathcal{S}(\mathbb{R}^n)$. Since $1 + |y| \le (1 + |x|)(1 + |x - y|)$, for $|\alpha| \le N$ we have
$$ |y^\alpha| \le (1 + |x|)^N (1 + |x - y|)^N . $$ {#eq:tdis-shift}
Hence $q_N(\varphi(x - \cdot)) \le C' (1 + |x|)^N q_{2N}(\varphi)$, by @eq:tdis-weight, and
$$ |(T * \varphi)(x)| \le C'' \, (1 + |x|)^N q_{2N}(\varphi) . $$ {#eq:tdis-growth}
For the derivative in the direction $e_j$, let $0 < |t| \le 1$ and
$$ \theta_t(y) = \tfrac1t \big( \varphi(x + t e_j - y) - \varphi(x - y) \big) - \partial_j \varphi(x - y) . $$
By Taylor's formula $|\partial^\gamma \theta_t(y)| \le 2|t| \, \sup_{|r| \le 1} |\partial_j^2 \partial^\gamma \varphi(x - y + r e_j)|$. With @eq:tdis-shift this gives $q_N(\theta_t) \le C''' |t| (1 + |x|)^N q_{2N + 2}(\varphi)$, which tends to $0$ with $t$. So $T(\theta_t) \to 0$, which says that $\partial_j (T * \varphi)(x)$ exists and equals $(T * \partial_j \varphi)(x)$. By @eq:tdis-growth for $\partial_j \varphi$ in place of $\varphi$, and by induction on the order, all derivatives exist and grow at most like $(1 + |x|)^N$. Finally $\partial_{y_j} \big( \varphi(x - y) \big) = -(\partial_j \varphi)(x - y)$ gives $(\partial_j T) * \varphi = T * \partial_j \varphi$.

Part 2. We must move $T$ out of the integral $\int T(\varphi(x - \cdot)) \, \psi(x) \, dx$. For $t > 0$ let
$$ S_t(y) = t^n \sum_{k \in \mathbb{Z}^n} \psi(t k) \, \varphi(t k - y) , $$
a Riemann sum for $\int \psi(x) \varphi(x - y) \, dx = (\tilde \varphi * \psi)(y)$. For fixed $\alpha$ and $\beta$ consider $F_y(x) = y^\alpha \partial_y^\beta \big( \psi(x) \varphi(x - y) \big)$. By @eq:tdis-shift and the decay of $\psi$, $|F_y(x)|$ and $|\nabla_x F_y(x)|$ are at most $M (1 + |x|^2)^{-n}$, with $M$ independent of $y$. So the series for $S_t$ converges in each seminorm. On a cube of side $t \le 1$ the values of $F_y$ differ by at most $\sqrt n \, t$ times the largest gradient. The sum over the cubes gives $\lVert S_t - \tilde \varphi * \psi \rVert_{\alpha, \beta} \le C M t$. Hence $S_t \to \tilde \varphi * \psi$ in $\mathcal{S}(\mathbb{R}^n)$, and
$$ T(\tilde \varphi * \psi) = \lim_{t \to 0} T(S_t) = \lim_{t \to 0} t^n \sum_k \psi(tk) \, (T * \varphi)(tk) = \int \psi \, (T * \varphi) \, dx . $$
The last step holds because $\psi \, (T * \varphi)$ lies in $\mathcal{S}(\mathbb{R}^n)$, by part 1.
:::

## Weak-star convergence

As for the dual of a normed space (@def:wtop-weak-star), the weak-star topology of $\mathcal{S}'(\mathbb{R}^n)$ is the topology whose open sets are the unions of the sets
$$ V(T; \varphi_1, \dots, \varphi_r; \varepsilon) = \{ S \in \mathcal{S}'(\mathbb{R}^n) : |S(\varphi_i) - T(\varphi_i)| < \varepsilon \text{ for } i = 1, \dots, r \} , $$ {#eq:tdis-weak-star}
with $T \in \mathcal{S}'(\mathbb{R}^n)$, $\varphi_1, \dots, \varphi_r \in \mathcal{S}(\mathbb{R}^n)$ and $\varepsilon > 0$. A sequence or a net $T_k$ converges to $T$ in this topology exactly when $T_k(\varphi) \to T(\varphi)$ for every $\varphi \in \mathcal{S}(\mathbb{R}^n)$. We write $T_k \to T$ in $\mathcal{S}'(\mathbb{R}^n)$.

By @eq:tdis-gauss-limit, $G_\delta \to \delta_0$ in $\mathcal{S}'(\mathbb{R})$ as $\delta \to 0$. By the Riemann-Lebesgue lemma (@thm:ftr-riemann-lebesgue), $e^{2\pi i k x} \to 0$ as $k \to \infty$, although every function has absolute value $1$. If $g_k \to g$ almost everywhere and $|g_k| \le G$ with a fixed $G$ as in part 1 of @prop:tdis-examples, then $g_k \to g$ in $\mathcal{S}'(\mathbb{R}^n)$, by dominated convergence.

The operations of @prop:tdis-operations keep limits: if $T_k \to T$, then $T_k(A \varphi) \to T(A \varphi)$ for each $\varphi$. So $\partial^\beta T_k \to \partial^\beta T$ always. For functions, convergence of $g_k$ says nothing about $g_k'$. In $\mathcal{S}'$ it does.

::: check chk:tdis-operations
1. Compute $x^2 \delta''$ on $\mathbb{R}$.
2. For $t > 0$, show that the composition $\delta(t \, \cdot)$ on $\mathbb{R}^n$ is $t^{-n} \delta$.
3. What is $T * \varphi$ for $T = 1$, and for $T = x$ on $\mathbb{R}$?
:::
