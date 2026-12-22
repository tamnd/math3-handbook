---
title: Waves
---

## Three kernels with one transform

For the wave operator $\Box = \partial_t^2 - \Delta$ (speed $1$) take the transform in $x$. The solution of $u_{tt} = \Delta u$ with $u = 0$ and $u_t = h$ at $t = 0$ has $\hat u(\xi, t) = S_t(\xi) \hat h(\xi)$ with the factor of @eq:fpde-wave-factors,
$$ S_t(\xi) = \frac{\sin(2\pi t|\xi|)}{2\pi|\xi|} \quad (\xi \ne 0) , \qquad S_t(0) = t . $$ {#eq:pfs-wave-factor}
A push at the point $0$ is $h = \delta$ with $\hat h = 1$. So its effect at the time $t$ is the inverse transform of $S_t$. For $n \ge 2$ the function $S_t$ is not integrable, and we must guess the inverse. The formulas of Chapter 6 tell us what to try. For $t > 0$ let $W_t$ be the following positive measure on $\mathbb{R}^n$:

- for $n = 1$, the measure with the density $\frac12$ on $(-t, t)$ and $0$ elsewhere;
- for $n = 2$, the measure with the density $\frac{1}{2\pi\sqrt{t^2 - |x|^2}}$ on $|x| < t$ and $0$ elsewhere;
- for $n = 3$, the measure $\frac{1}{4\pi t} \, dS$ on the sphere $|x| = t$, where $dS$ is its surface measure.

The formula for $S_t$ is the same in each dimension, but the kernels are quite different (@fig:pfs-wave-kernels). Define $W$ on $\mathbb{R}^n \times \mathbb{R}$ by
$$ \langle W, \varphi \rangle = \int_0^\infty \int_{\mathbb{R}^n} \varphi(x, t) \, dW_t(x) \, dt , \qquad \varphi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R}) . $$ {#eq:pfs-wave-solution}

::: figure fig:pfs-wave-kernels {fig=n9-pfs-wave-kernels width=0.95}
The kernels $W_1$ in the dimensions $1$, $2$ and $3$, against the distance from the origin. For $n = 1$ the density is $\frac12$. For $n = 2$ it is $\frac{1}{2\pi} = 0.159$ at the origin and infinite at the edge. For $n = 3$ there is no density: the mass $1$ lies on the unit sphere, and the arrow stands for it. All three have the total mass $1$ and, as functions of $|\xi|$, the transform $\frac{\sin 2\pi|\xi|}{2\pi|\xi|}$.
:::

::: theorem thm:pfs-wave (The wave kernels in dimensions one, two and three)
Let $n \in \{ 1, 2, 3 \}$.

1. For $t > 0$ the measure $W_t$ has the total mass $t$, and $\int e^{-2\pi i x \cdot \xi} \, dW_t(x) = S_t(\xi)$ for all $\xi \in \mathbb{R}^n$.
2. The functional $W$ is a distribution, and $\Box W = \delta$ on $\mathbb{R}^n \times \mathbb{R}$.
3. The support of $W$ is the solid cone $\{ |x| \le t \}$ for $n = 1$ and $n = 2$. For $n = 3$ it is only the surface $\{ |x| = t \}$, with $t \ge 0$.
:::

::: proof
The plan: we compute the transform on the line, then on the sphere in $\mathbb{R}^3$, and go down from $\mathbb{R}^3$ to $\mathbb{R}^2$. Part 2 is an integration by parts in $t$ for each $\xi$.

*Step 1: $n = 1$.* We have $\frac12 \int_{-t}^t e^{-2\pi i x\xi} \, dx = \frac{\sin 2\pi t\xi}{2\pi\xi}$ for $\xi \ne 0$. This function is even in $\xi$. For $\xi = 0$ the value is $t$.

*Step 2: $n = 3$.* The measure does not change under rotations, so let $\xi = |\xi| e_3$. By Archimedes, the part of the sphere $|x| = t$ between two heights $x_3$ has the area $2\pi t$ times the difference of the heights. Hence
$$ \frac{1}{4\pi t} \int_{|x| = t} e^{-2\pi i x_3|\xi|} \, dS(x) = \frac{1}{4\pi t} \int_{-t}^t e^{-2\pi i s|\xi|} \, 2\pi t \, ds = \frac12 \int_{-t}^t e^{-2\pi i s|\xi|} \, ds = S_t(\xi) . $$
The mass is the value at $\xi = 0$, that is $\frac{4\pi t^2}{4\pi t} = t$.

*Step 3: $n = 2$.* Let $\chi$ be continuous and bounded on $\mathbb{R}^2$. The sphere $|x| = t$ in $\mathbb{R}^3$ consists of the two graphs $x_3 = \pm\sqrt{t^2 - x_1^2 - x_2^2}$ and a circle of area $0$. The area element of each graph is $\frac{t}{\sqrt{t^2 - x_1^2 - x_2^2}} \, dx_1 \, dx_2$. So
$$ \frac{1}{4\pi t} \int_{|x| = t} \chi(x_1, x_2) \, dS(x) = \frac{2}{4\pi t} \int_{|y| < t} \chi(y) \, \frac{t}{\sqrt{t^2 - |y|^2}} \, dy = \int_{\mathbb{R}^2} \chi \, dW_t . $$
This is @eq:pwv-disc-mean in other letters. For $\chi(y) = e^{-2\pi i y \cdot \xi}$ the left side is the transform of the kernel in $\mathbb{R}^3$ at the point $(\xi, 0)$. By Step 2 it is $S_t(\xi)$, since $|(\xi, 0)| = |\xi|$. This proves part 1.

*Step 4: $W$ is a distribution.* The measure $W_t$ is $t$ times the image of $W_1$ under $x \mapsto tx$, so $\int \varphi(x, t) \, dW_t(x) = t \int \varphi(tx, t) \, dW_1(x)$ is continuous in $t$. Its modulus is at most $t \sup|\varphi|$. If $\varphi = 0$ for $t \ge T$, then $|\langle W, \varphi \rangle| \le \frac{T^2}{2} \sup|\varphi|$.

*Step 5: the transform in $x$.* Let $\varphi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ and $\hat\varphi(\xi, t) = \int \varphi(x, t) e^{-2\pi i x \cdot \xi} \, dx$. As $\varphi$ is smooth and is $0$ outside a compact set, $\hat\varphi$ and its derivatives in $t$ are at most $C_N (1 + |\xi|)^{-N}$ for each $N$, uniformly in $t$. By inversion (@thm:ftr-inversion) $\varphi(x, t) = \int \hat\varphi(\xi, t) e^{2\pi i x \cdot \xi} \, d\xi$. We integrate over $W_t$ and use Fubini's theorem, part 1 and $S_t(-\xi) = S_t(\xi)$:
$$ \int \varphi(x, t) \, dW_t(x) = \int_{\mathbb{R}^n} S_t(\xi) \, \hat\varphi(\xi, t) \, d\xi . $$

*Step 6: the equation.* The operator $\Box$ is its own transpose, and $\Box\varphi$ has the transform $\hat\varphi_{tt} + 4\pi^2|\xi|^2 \hat\varphi$. By Step 5 and Fubini's theorem, which applies since $|S_t| \le t$,
$$ \langle \Box W, \varphi \rangle = \langle W, \Box\varphi \rangle = \int_{\mathbb{R}^n} \int_0^\infty S_t \, \big( \hat\varphi_{tt} + 4\pi^2|\xi|^2 \hat\varphi \big) \, dt \, d\xi . $$
Fix $\xi$. We integrate by parts twice in $t$. The terms at large $t$ are $0$. Since $\partial_t^2 S_t = -4\pi^2|\xi|^2 S_t$, the integrals cancel, and the inner integral is $-S_0 \hat\varphi_t(\xi, 0) + (\partial_t S_t)|_{t=0} \, \hat\varphi(\xi, 0)$. Here $S_0 = 0$ and $\partial_t S_t = \cos(2\pi t|\xi|)$ is $1$ at $t = 0$. So $\langle \Box W, \varphi \rangle = \int \hat\varphi(\xi, 0) \, d\xi = \varphi(0, 0)$.

*Step 7: the support.* For $n = 1$ and $n = 2$ the density is positive on the open cone $|x| < t$ and $0$ outside its closure. For $n = 3$, a test function that is $0$ on the surface gives $\langle W, \varphi \rangle = 0$, and a test function $\varphi \ge 0$ with $\varphi(x, t) > 0$ at a point of the surface with $t > 0$ gives a positive value. The support is closed, so it contains the origin.
:::

::: figure fig:pfs-forward {fig=n9-pfs-forward width=0.95}
The support of $W$ in space and time. For $n = 1$ (a) and $n = 2$ (b) it is the solid cone $|x| \le t$. For $n = 3$ (c) it is only the surface $|x| = t$, drawn here with two of the three space variables. A listener at a fixed point $x$ hears the push from the time $|x|$ on in (a) and (b), and only at the time $|x|$ in (c).
:::

The supports of @fig:pfs-forward contain two facts from Chapter 6. The signal has the speed at most $1$, and Huygens' principle holds in $\mathbb{R}^3$ but not in $\mathbb{R}^2$ (@prop:pwv-huygens).

::: example ex:pfs-kirchhoff (Kirchhoff's formula again)
Let $n = 3$ and $g, h \in \mathcal{S}(\mathbb{R}^3)$. By @thm:fpde-wave the solution of $u_{tt} = \Delta u$ with $u = g$ and $u_t = h$ at $t = 0$ has $\hat u = \partial_t S_t \, \hat g + S_t \, \hat h$. The function $S_t \hat h$ is the transform of the smooth function
$$ \int h(x - y) \, dW_t(y) = \frac{1}{4\pi t} \int_{|y| = t} h(x - y) \, dS(y) = t \, M_h(x, t) , $$
where $M_h(x, t)$ is the mean of $h$ over the sphere of radius $t$ around $x$. So $u = \partial_t(t M_g) + t M_h$, which is @eq:pwv-kirchhoff. For a source $f \in C_c^\infty(\mathbb{R}^3 \times \mathbb{R})$ the solution $W * f$ is
$$ (W * f)(x, t) = \int_0^\infty \frac{1}{4\pi s} \int_{|y| = s} f(x - y, t - s) \, dS(y) \, ds = \int_{\mathbb{R}^3} \frac{f(x - y, t - |y|)}{4\pi|y|} \, dy , $$
the retarded potential @eq:pwv-retarded. Chapter 6 needed the equation for spherical means. Here the formula comes from one integral, @thm:pfs-wave in Step 2. In exchange, Chapter 6 needs only two or three derivatives of the data, and no decay.
:::

## No other solution without a past

::: proposition prop:pfs-forward (Uniqueness of the forward solution)
Let $n \in \{ 1, 2, 3 \}$.

1. If $D \in \mathcal{D}'(\mathbb{R}^n \times \mathbb{R})$ satisfies $\Box D = 0$, and $D = 0$ on the open set $\{ t < 0 \}$, then $D = 0$.
2. $W$ is the only forward fundamental solution of $\Box$ on $\mathbb{R}^n \times \mathbb{R}$.
:::

::: proof
We test $D$ with $\Box\psi$, where $\psi$ comes from $W$. The support of $\psi$ is not compact, but the part of it that $D$ can see is compact.

Let $\varphi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ be $0$ unless $|x| \le R$ and $|t| \le R$. Let $\psi(y, s) = \langle W, \varphi(y + \cdot, s + \cdot) \rangle$. By @lem:pfs-testing $\psi$ is smooth and $\Box\psi = \varphi$, and each point of its support has the form $(y, s) = (a - x, b - t)$ with $|a| \le R$, $|b| \le R$ and $|x| \le t$. If also $s \ge -1$, then $t = b - s \le R + 1$. So $|x| \le R + 1$ and $|y| \le 2R + 1$, and $-1 \le s \le R$. Hence the part of $\operatorname{supp} \psi$ in $s \ge -1$ is compact.

Let $\chi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ be $1$ on a neighborhood of this compact set. The function $(1 - \chi)\psi$ is $0$ for $s > -1$. So $\varphi - \Box(\chi\psi) = \Box\big( (1 - \chi)\psi \big)$ is a test function with support in $s \le -1$, where $D$ is $0$. Therefore
$$ \langle D, \varphi \rangle = \langle D, \Box(\chi\psi) \rangle = \langle \Box D, \chi\psi \rangle = 0 . $$
For part 2, the difference of two forward fundamental solutions is a $D$ as in part 1.
:::

The proof used finite speed: the support of $W$ is so narrow that a bounded part of the past belongs to each point. For the heat operator the support of $E$ is the whole half-space $t \ge 0$, the compactness fails, and Tychonoff's function shows that the conclusion fails as well. The *backward* solution, $W$ reflected in $t$, is also a fundamental solution of $\Box$. It answers another question: which waves come together at $0$ and are absorbed there?

::: check chk:pfs-wave
1. In which dimensions is $W_t$ given by a bounded function?
2. Let $n = 3$ and $f(x, t) = \varphi(x)$ for all $t \in \mathbb{R}$, with $\varphi \in C_c^\infty(\mathbb{R}^3)$. Compute $\int W * f$ as in @ex:pfs-kirchhoff. Which potential do you find?
3. Let $D$ be the function $1$ for $x > t$ and $0$ for $x \le t$ on $\mathbb{R} \times \mathbb{R}$. Show that $\Box D = 0$. Why is this no contradiction to @prop:pfs-forward?
:::
