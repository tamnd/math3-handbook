---
title: Ladder operators
---

The **quantum harmonic oscillator** is $H = -\frac{d^2}{dx^2} + x^2$, first on $\mathcal{S}(\mathbb{R})$. On $\mathcal{S}(\mathbb{R})$ let
$$ a = \frac{1}{\sqrt 2} \Big( x + \frac{d}{dx} \Big) , \qquad a^* = \frac{1}{\sqrt 2} \Big( x - \frac{d}{dx} \Big) . $$ {#eq:schr-ladder}
Both map $\mathcal{S}(\mathbb{R})$ into itself, and integration by parts gives $\langle a f, g \rangle = \langle f, a^* g \rangle$ for $f, g \in \mathcal{S}(\mathbb{R})$. The operator $a$ is the **annihilation operator** and $a^*$ the **creation operator**; together they are the ladder operators. N8 used the pair $C, D$ of @eq:uncp-ladder, which is the same pair after a change of scale.

::: proposition prop:schr-ladder (The ladder operators)
On $\mathcal{S}(\mathbb{R})$, with $[a, a^*] = a a^* - a^* a$:

1. $[a, a^*] = 1$;
2. $H = 2 a^* a + 1 = 2 a a^* - 1$;
3. $H a^* = a^* (H + 2)$ and $H a = a (H - 2)$.
:::

::: proof
For $f \in \mathcal{S}(\mathbb{R})$,
$$ 2 a a^* f = (x + \tfrac{d}{dx})(x f - f') = x^2 f - x f' + f + x f' - f'' = -f'' + x^2 f + f , $$
$$ 2 a^* a f = (x - \tfrac{d}{dx})(x f + f') = x^2 f + x f' - f - x f' - f'' = -f'' + x^2 f - f . $$
The difference gives part 1, and each line gives one form of part 2. For part 3, parts 1 and 2 give $H a^* = 2 a^* (a a^*) + a^* = 2 a^* (a^* a + 1) + a^* = a^* (H + 2)$, and $H a = (2 a a^* - 1) a = a (2 a^* a - 1) = a (H - 2)$.
:::

Part 3 is the ladder: if $H f = \lambda f$, then $H a^* f = (\lambda + 2) a^* f$ and $H a f = (\lambda - 2) a f$. Going down must stop, since $\langle f, H f \rangle = \lVert f' \rVert^2 + \lVert x f \rVert^2 > 0$ for $f \ne 0$. It stops at a function with $a \varphi_0 = 0$, that is $\varphi_0' = -x \varphi_0$, so $\varphi_0(x) = \pi^{-1/4} e^{-x^2/2}$, normalized by $\int e^{-x^2} \, dx = \sqrt\pi$. Going up, let
$$ \varphi_n = \frac{1}{\sqrt{n!}} (a^*)^n \varphi_0 , \qquad n \ge 0 . $$ {#eq:schr-phi}
Then $a^* \varphi_n = \sqrt{n+1} \, \varphi_{n+1}$ by definition, and $a \varphi_n = \sqrt n \, \varphi_{n-1}$ by induction: by part 1,
$$ a \varphi_{n+1} = \frac{(a^* a + 1) \varphi_n}{\sqrt{n+1}} = \frac{\sqrt n \, a^* \varphi_{n-1} + \varphi_n}{\sqrt{n+1}} = \sqrt{n+1} \, \varphi_n . $$
So $H \varphi_n = (2 a^* a + 1) \varphi_n = (2n + 1) \varphi_n$, and $\lVert \varphi_{n+1} \rVert^2 = \langle \varphi_n, a a^* \varphi_n \rangle / (n + 1) = \lVert \varphi_n \rVert^2$. Eigenvectors of the symmetric $H$ for different eigenvalues are orthogonal, so the $\varphi_n$ are orthonormal. By @eq:plch-hermite-step, $(x - \frac{d}{dx})(H_n(x) e^{-x^2/2}) = H_{n+1}(x) e^{-x^2/2}$ for the Hermite polynomials $H_n$ of N8, so
$$ \varphi_n(x) = \big( 2^n n! \sqrt\pi \big)^{-1/2} H_n(x) \, e^{-x^2/2} . $$ {#eq:schr-hermite}
These Hermite functions are not the $h_n$ of @def:plch-hermite, which belong to $e^{-\pi x^2}$. @fig:schr-ladder shows them on their levels.

::: figure fig:schr-ladder {fig=n12-schr-ladder width=0.95}
The potential $x^2$, the levels $2n + 1$ for $n = 0, \ldots, 4$, and on each level the Hermite function $\varphi_n$, drawn to scale above it. The arrows on the right are $a^*$, which raises a level by $2$, and $a$, which lowers it; $a$ sends $\varphi_0$ to $0$.
:::

::: example ex:schr-first-hermite (The first three Hermite functions)
From $\varphi_0 = \pi^{-1/4} e^{-x^2/2}$ and $\varphi_0' = -x \varphi_0$, $\varphi_1 = a^* \varphi_0 = \frac{1}{\sqrt 2} (x \varphi_0 + x \varphi_0) = \sqrt 2 \, x \varphi_0$. Next $(x - \frac{d}{dx})(x \varphi_0) = x^2 \varphi_0 - \varphi_0 + x^2 \varphi_0 = (2x^2 - 1) \varphi_0$, so
$$ \varphi_1(x) = \frac{\sqrt 2 \, x}{\pi^{1/4}} e^{-x^2/2} , \qquad \varphi_2(x) = \frac{a^* \varphi_1}{\sqrt 2} = \frac{2x^2 - 1}{\sqrt 2 \, \pi^{1/4}} e^{-x^2/2} . $$
They agree with @eq:schr-hermite for $H_1 = 2x$ and $H_2 = 4x^2 - 2$.
:::

N8 shows that nothing else is in the spectrum. Let $(V f)(y) = (2\pi)^{-1/4} f(y / \sqrt{2\pi})$. The substitution $y = \sqrt{2\pi} \, x$ shows that $V$ is unitary on $L^2(\mathbb{R})$ and maps $\mathcal{S}(\mathbb{R})$ onto itself. For $A = -\frac{d^2}{dx^2} + 4\pi^2 x^2$, the operator of @prop:uncp-oscillator and @prop:spub-oscillator, the chain rule gives $V A V^{-1} = 2\pi H$ on $\mathcal{S}(\mathbb{R})$. By @def:plch-hermite, $V e_n$ is a positive multiple of $H_n(y) e^{-y^2/2}$ and a unit vector, so $V e_n = \varphi_n$.

::: corollary cor:schr-oscillator-spectrum (The spectrum of the oscillator)
The closure $\bar H$ of $H$ on $\mathcal{S}(\mathbb{R})$ is self-adjoint. The $\varphi_n$ form an orthonormal basis of $L^2(\mathbb{R})$, $\bar H \varphi_n = (2n + 1) \varphi_n$, and
$$ \sigma(\bar H) = \{ 2n + 1 : n \ge 0 \} , $$
with each eigenvalue simple. For a Borel function $f$, $f(\bar H) u = \sum_{n \ge 0} f(2n + 1) \langle \varphi_n, u \rangle \varphi_n$ on $D(f(\bar H)) = \{ u : \sum_n |f(2n + 1)|^2 |\langle \varphi_n, u \rangle|^2 < \infty \}$.
:::

::: proof
$V$ maps the graph of $A$ on $\mathcal{S}(\mathbb{R})$ onto the graph of $2\pi H$, so it maps the closures onto each other, and $\bar H = (2\pi)^{-1} V \bar A V^{-1}$. By @prop:spub-oscillator, $\bar A$ is self-adjoint with the eigenvectors $e_n$, the eigenvalues $2\pi(2n + 1)$ and the matching spectrum and functional calculus; $V$ carries this over, with $V e_n = \varphi_n$. The $\varphi_n$ form a basis since the $e_n$ do (@thm:plch-hermite-basis). An eigenvector for $2n + 1$ is orthogonal to every $\varphi_m$ with $m \ne n$, so it is a multiple of $\varphi_n$.
:::

In quantum mechanics $2n + 1$ is the energy of the $n$-th state, and $a^*$ adds one quantum of energy $2$.

::: check chk:schr-ladder
1. Show that $x \varphi_n = \frac{1}{\sqrt 2} \big( \sqrt n \, \varphi_{n-1} + \sqrt{n+1} \, \varphi_{n+1} \big)$.
2. Why does no $f \ne 0$ in $L^2(\mathbb{R})$ satisfy $a^* f = 0$?
:::
