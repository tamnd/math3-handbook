---
title: Differentiable dependence
---

The last section found a candidate for the derivative of a solution with respect to its initial value, under the assumption that the derivative exists. This section proves that it exists when $D_{\mathbf{x}} \mathbf{f}$ is continuous. The proof is a second use of the method of @lem:dep-near: compare two solutions, but now with the linear approximation, and bound the remainder by Grönwall's inequality.

## The theorem

Let $U \subseteq \mathbb{R} \times \mathbb{R}^n$ be open, and let $\mathbf{f}$ and $D_{\mathbf{x}} \mathbf{f}$ be continuous on $U$. Then $\mathbf{f}$ is locally Lipschitz in $\mathbf{x}$ (@prop:exu-c1-lipschitz). Fix $t_0$. For $\boldsymbol{\xi}$ with $(t_0, \boldsymbol{\xi}) \in U$, let $\mathbf{x}(t; \boldsymbol{\xi})$ be the maximal solution with $\mathbf{x}(t_0; \boldsymbol{\xi}) = \boldsymbol{\xi}$, and let $X(t; \boldsymbol{\xi})$ be the solution of the variational equation @eq:dep-variational along it. As in @prop:dep-flow-continuous, the set $\Omega_{t_0}$ of the pairs $(t, \boldsymbol{\xi})$ where $\mathbf{x}(t; \boldsymbol{\xi})$ is defined is open. On $\mathbb{R}^{n \times n}$ we use the operator norm.

::: theorem thm:dep-differentiable (Differentiable dependence on the initial value)
The map $(t, \boldsymbol{\xi}) \mapsto \mathbf{x}(t; \boldsymbol{\xi})$ is of class $C^1$ on $\Omega_{t_0}$, and
$$ D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi}) = X(t; \boldsymbol{\xi}) . $$ {#eq:dep-derivative}
In particular, the flow of an autonomous system with a field of class $C^1$ is of class $C^1$ on $\Omega$, and $D\varphi_t(\boldsymbol{\xi})$ is the solution of the variational equation along $t \mapsto \varphi_t(\boldsymbol{\xi})$.
:::

::: proof
Fix $\boldsymbol{\xi}$, and write $\mathbf{x}(t) = \mathbf{x}(t; \boldsymbol{\xi})$, $A(t) = D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}(t))$ and $X(t) = X(t; \boldsymbol{\xi})$. Let $t_1 > t_0$ lie in the maximal interval. The case $t_1 < t_0$ follows by reversing the time, as before.

*Step 1: the derivative.* Take $r$, $K_r$, $L$ and $\delta$ as in the proof of @lem:dep-near, and let $C = e^{L(t_1 - t_0)}$. For $\lVert \mathbf{h} \rVert < \delta$ the solution $\mathbf{y}(t) = \mathbf{x}(t; \boldsymbol{\xi} + \mathbf{h})$ exists on $[t_0, t_1]$, and $\lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert \le C \lVert \mathbf{h} \rVert$. The map $D_{\mathbf{x}} \mathbf{f}$ is continuous on the compact set $K_r$, so it is bounded by some $M > 0$ there, and it is uniformly continuous there (@thm:uniform-continuity-rn). Let $\eta > 0$, and take $\rho \in (0, r]$ such that $\lVert D_{\mathbf{x}} \mathbf{f}(t, \mathbf{u}) - D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}(t)) \rVert \le \eta$ whenever $\lVert \mathbf{u} - \mathbf{x}(t) \rVert < \rho$.

Let $\lVert \mathbf{h} \rVert < \min(\delta, \rho / C)$, and let
$$ \mathbf{r}(t) = \mathbf{y}(t) - \mathbf{x}(t) - X(t) \mathbf{h} . $$
Then $\mathbf{r}(t_0) = \boldsymbol{\xi} + \mathbf{h} - \boldsymbol{\xi} - \mathbf{h} = \mathbf{0}$, and
$$ \mathbf{r}' = \mathbf{f}(t, \mathbf{y}) - \mathbf{f}(t, \mathbf{x}) - A(t) X(t) \mathbf{h} = \big[ \mathbf{f}(t, \mathbf{y}) - \mathbf{f}(t, \mathbf{x}) - A(t)(\mathbf{y} - \mathbf{x}) \big] + A(t) \mathbf{r} . $$
For fixed $t$ the map $\mathbf{g}(\mathbf{u}) = \mathbf{f}(t, \mathbf{u}) - A(t) \mathbf{u}$ on the ball $B(\mathbf{x}(t), \rho)$ has the derivative $D_{\mathbf{x}} \mathbf{f}(t, \mathbf{u}) - D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}(t))$, of norm at most $\eta$. The ball is convex and contains $\mathbf{x}(t)$ and $\mathbf{y}(t)$. So by @cor:chain-convex-lipschitz the bracket has the norm at most $\eta \lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert \le \eta C \lVert \mathbf{h} \rVert$. Integrate from $t_0$:
$$ \lVert \mathbf{r}(t) \rVert \le \int_{t_0}^t \big( M \lVert \mathbf{r}(s) \rVert + \eta C \lVert \mathbf{h} \rVert \big) \, ds . $$
@cor:dep-gronwall-affine with the constants $0$, $M$ and $\eta C \lVert \mathbf{h} \rVert$ gives
$$ \lVert \mathbf{r}(t) \rVert \le \frac{\eta C}{M} \big( e^{M(t_1 - t_0)} - 1 \big) \lVert \mathbf{h} \rVert \qquad (t_0 \le t \le t_1) . $$
The factor in front of $\lVert \mathbf{h} \rVert$ is as small as we want, by the choice of $\eta$. So $\mathbf{r}(t) / \lVert \mathbf{h} \rVert \to \mathbf{0}$ as $\mathbf{h} \to \mathbf{0}$, uniformly in $t \in [t_0, t_1]$. This is @eq:dep-derivative.

*Step 2: continuity of the derivative.* Let $\boldsymbol{\eta}_k \to \boldsymbol{\xi}$, and let $\mathbf{x}_k$, $A_k$ and $X_k$ belong to $\boldsymbol{\eta}_k$. By @lem:dep-near, $\mathbf{x}_k \to \mathbf{x}$ uniformly on $[t_0, t_1]$, and for large $k$ the graph of $\mathbf{x}_k$ lies in $K_r$. By the uniform continuity of $D_{\mathbf{x}} \mathbf{f}$ on $K_r$, $\varepsilon_k = \max_{[t_0, t_1]} \lVert A_k(t) - A(t) \rVert \to 0$. By @ex:dep-gronwall-norm, $\lVert X_k(t) \rVert \le e^{M(t_1 - t_0)} = B$. The difference $Z_k = X_k - X$ solves
$$ Z_k' = A(t) Z_k + \big( A_k(t) - A(t) \big) X_k , \qquad Z_k(t_0) = 0 , $$
so $\lVert Z_k(t) \rVert \le \int_{t_0}^t \big( M \lVert Z_k(s) \rVert + \varepsilon_k B \big) \, ds$, and @cor:dep-gronwall-affine gives $\lVert Z_k(t) \rVert \le (\varepsilon_k B / M)(e^{M(t_1 - t_0)} - 1) \to 0$, uniformly in $t$. Together with the continuity of each $X$ in $t$, this proves that $(t, \boldsymbol{\eta}) \mapsto X(t; \boldsymbol{\eta})$ is continuous.

*Step 3: class $C^1$.* The partial derivatives of $\mathbf{x}(t; \boldsymbol{\xi})$ in $\boldsymbol{\xi}$ are the columns of $X(t; \boldsymbol{\xi})$, and the partial derivative in $t$ is $\mathbf{f}(t, \mathbf{x}(t; \boldsymbol{\xi}))$. Both are continuous on $\Omega_{t_0}$, by Step 2 and @prop:dep-parameters. By @thm:c1-implies-differentiable the map is of class $C^1$.
:::

For an autonomous field of class $C^1$ each time-$t$ map $\varphi_t$ is of class $C^1$ on the open set $W_t$, and so is its inverse $\varphi_{-t}$. So $\varphi_t$ is a [[diffeomorphism]] of $W_t$ onto $W_{-t}$. Its derivative $X(t)$ is invertible, and the next section gives a formula for its determinant.

The hypothesis is needed. The field $f(x) = |x|$ is Lipschitz but not differentiable at $0$, and its flow is $\varphi_t(\xi) = \xi e^t$ for $\xi \ge 0$ and $\varphi_t(\xi) = \xi e^{-t}$ for $\xi < 0$. For $t \ne 0$ the time-$t$ map has a corner at $\xi = 0$, with the one-sided derivatives $e^t$ and $e^{-t}$.

## Higher derivatives

If $\mathbf{f}$ has more derivatives, so does the solution. The proof applies the theorem to the larger system for $\mathbf{x}$ and $X$ together.

::: corollary cor:dep-ck (Fields of class $C^k$)
Let $\mathbf{f}$ be of class $C^k$ on $U$, with $k \ge 1$. Then $(t, \boldsymbol{\xi}) \mapsto \mathbf{x}(t; \boldsymbol{\xi})$ is of class $C^k$ on $\Omega_{t_0}$.
:::

::: proof
By induction on $k$. The case $k = 1$ is @thm:dep-differentiable. Let $k \ge 2$, and consider the system
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}) , \qquad Y' = D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}) Y $$
for $(\mathbf{x}, Y) \in \mathbb{R}^n \times \mathbb{R}^{n \times n}$. Its right side is of class $C^{k - 1}$. By the induction hypothesis its solution with the initial value $(\boldsymbol{\xi}, \Xi)$ at $t_0$ is of class $C^{k - 1}$ in $(t, \boldsymbol{\xi}, \Xi)$. With $\Xi = I$ its components are $\mathbf{x}(t; \boldsymbol{\xi})$ and $X(t; \boldsymbol{\xi})$. So all first partial derivatives of $\mathbf{x}(t; \boldsymbol{\xi})$, namely $\mathbf{f}(t, \mathbf{x}(t; \boldsymbol{\xi}))$ and the columns of $X(t; \boldsymbol{\xi})$, are of class $C^{k - 1}$, and $\mathbf{x}$ is of class $C^k$.
:::

For a field of class $C^\infty$, such as a polynomial field or the pendulum, the flow is of class $C^\infty$.

## Parameters and initial times

The trick of @prop:dep-parameters gives the derivative with respect to a parameter. Let $\mathbf{f}(t, \mathbf{x}, \boldsymbol{\mu})$ be of class $C^1$, and write $\mathbf{x}(t; \boldsymbol{\mu})$ for the solution with a fixed initial value $\mathbf{x}(t_0) = \boldsymbol{\xi}$.

::: corollary cor:dep-parameter-derivative (The derivative in a parameter)
The solution $\mathbf{x}(t; \boldsymbol{\mu})$ is of class $C^1$ in $(t, \boldsymbol{\mu})$, and $Z(t) = D_{\boldsymbol{\mu}} \mathbf{x}(t; \boldsymbol{\mu})$, an $n \times m$ matrix, solves
$$ Z' = D_{\mathbf{x}} \mathbf{f}\big(t, \mathbf{x}(t), \boldsymbol{\mu}\big) Z + D_{\boldsymbol{\mu}} \mathbf{f}\big(t, \mathbf{x}(t), \boldsymbol{\mu}\big) , \qquad Z(t_0) = 0 . $$ {#eq:dep-parameter-variational}
:::

::: proof
The system $\mathbf{x}' = \mathbf{f}(t, \mathbf{x}, \mathbf{m})$, $\mathbf{m}' = \mathbf{0}$ has a right side of class $C^1$ in $(\mathbf{x}, \mathbf{m})$, with the Jacobian matrix $\begin{bmatrix} A(t) & B(t) \\ 0 & 0 \end{bmatrix}$, where $A = D_{\mathbf{x}} \mathbf{f}$ and $B = D_{\boldsymbol{\mu}} \mathbf{f}$ along the solution. By @thm:dep-differentiable its solution is of class $C^1$ in the initial value $(\boldsymbol{\xi}, \boldsymbol{\mu})$. The derivative with respect to the initial value of $\mathbf{m}$ is the right block column $\begin{bmatrix} Z \\ W \end{bmatrix}$ of the solution of the variational equation, with the initial value $\begin{bmatrix} 0 \\ I \end{bmatrix}$. The variational equation gives $W' = 0$, so $W = I$, and then $Z' = AZ + B$.
:::

The equation @eq:dep-parameter-variational is the variational equation with a source term. Its solution, by the variation of constants of Chapter 2 in the constant case and of Chapter 5 in general, is an integral of the source along the solution, carried forward by the linear flow.

::: example ex:dep-secular (A wrong frequency)
The oscillator $x'' = -\omega^2 x$ with $x(0) = 1$, $x'(0) = 0$ has the solution $x(t; \omega) = \cos \omega t$. Its derivative in $\omega$ is
$$ z(t) = \frac{\partial x}{\partial \omega} = -t \sin \omega t . $$
We can also find $z$ from @eq:dep-parameter-variational without the formula for $x$. Differentiate $x'' = -\omega^2 x$ in $\omega$: $z'' = -\omega^2 z - 2\omega x$, with $z(0) = z'(0) = 0$. For $\omega = 1$ this is $z'' + z = -2\cos t$, a forced oscillator in resonance, and its solution grows like $t$ (@prop:lsys-resonance). The amplitude of $z$ grows without bound, although all the solutions $\cos \omega t$ stay bounded. An error $\Delta\omega$ in the frequency gives an error of about $t\, \Delta\omega$ in the phase, and after the time $\pi/\Delta\omega$ the two oscillations have opposite signs.
:::

Terms such as $t \sin \omega t$, which grow with the time although the motion is bounded, are called secular terms. They show that the first-order change in a parameter can be good for a long time and still give no bound for all time.

The derivative with respect to the initial time follows in the same way. If $\mathbf{x}(t; t_0, \boldsymbol{\xi})$ is the solution with $\mathbf{x}(t_0) = \boldsymbol{\xi}$, then
$$ \frac{\partial \mathbf{x}}{\partial t_0}(t; t_0, \boldsymbol{\xi}) = -X(t) \, \mathbf{f}(t_0, \boldsymbol{\xi}) , $$
where $X$ solves the variational equation with $X(t_0) = I$. To see this, note that $\mathbf{x}(t; t_0 + s, \mathbf{x}(t_0 + s; t_0, \boldsymbol{\xi})) = \mathbf{x}(t; t_0, \boldsymbol{\xi})$, since both sides are the same solution. Differentiate in $s$ at $s = 0$ with the chain rule; this is @exr:dep-initial-time.

::: check chk:dep-differentiable
1. The solution of $x' = \mu x$, $x(0) = 1$ is $e^{\mu t}$. Check that $z = \partial x / \partial \mu$ solves @eq:dep-parameter-variational.
2. Is the flow of $x' = x^{1/3}$ near $0$ covered by @thm:dep-differentiable?
3. Why does the proof of @thm:dep-differentiable need the uniform continuity of $D_{\mathbf{x}} \mathbf{f}$ on a compact set, and not only its continuity at the points of the solution?
:::
