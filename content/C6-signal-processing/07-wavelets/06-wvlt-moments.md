---
title: Vanishing moments
---

On the ramp of @ex:wvlt-four-taps the details of the four-tap filter are $0$, and those of Haar are not. The reason is an equation of the filter at the frequency $\pi$. In this section $h$ is a filter as in @thm:wvlt-cohen, and $\varphi$ and $\psi$ are its functions. Both have bounded support, so all integrals below exist.

::: definition def:wvlt-vanishing-moments (Vanishing moments)
A function $\psi$ with bounded support has $p$ **vanishing moments** if
$$ \int_{\mathbb{R}} x^m \, \psi(x) \, dx = 0 \qquad \text{for } m = 0, 1, \dots, p - 1 . $$ {#eq:wvlt-moments}
:::

::: lean def:wvlt-vanishing-moments
:::

Then $\psi$ is orthogonal to every polynomial of degree below $p$, and so is every $\psi_{j, k}$. The Haar wavelet has one vanishing moment, since its first moment is $\int x \, \psi(x) \, dx = -\frac14$.

::: proposition prop:wvlt-strang-fix (Moments, zeros and polynomials) {lean="none: the equivalence of vanishing moments, zeros of m_0 and the reproduction of polynomials needs the Strang-Fix theory on L^2 of the line, which Mathlib does not have"}
For $p \ge 1$ the following are equivalent.

1. The wavelet $\psi$ has $p$ vanishing moments.
2. The function $m_0$ has a zero of order at least $p$ at $\omega = \pi$.
3. For every polynomial $q$ of degree $m < p$ there is a polynomial $\tilde q$ of degree $m$ with
$$ q(x) = \sum_{k \in \mathbb{Z}} \tilde q(k) \, \varphi(x - k) \qquad \text{for almost every } x . $$ {#eq:wvlt-polynomials}
:::

The sum in part 3 has finitely many nonzero terms at each $x$. So near each point a polynomial of degree below $p$ is a combination of translates of $\varphi$, although $\varphi$ may look rough.

::: proof
*1 and 2.* The transform $\hat\psi$ is smooth, and its derivative of order $m$ at $0$ is $(-2\pi i)^m \int x^m \psi(x) \, dx$ by @prop:ftr-derivative, used $m$ times. So part 1 says that $\hat\psi$ has a zero of order at least $p$ at $0$. By @eq:wvlt-psi and @eq:wvlt-m1
$$ \hat\psi(\xi) = m_1(\pi\xi) \, \hat\varphi\big( \tfrac\xi2 \big) = -e^{-i\pi\xi} \, \overline{m_0(\pi\xi + \pi)} \, \hat\varphi\big( \tfrac\xi2 \big) , \qquad \hat\varphi(0) = 1 . $$
So the orders of the zeros of $\hat\psi$ at $0$ and of $m_0$ at $\pi$ are the same.

*2 implies 3.* First, $\hat\varphi$ has a zero of order at least $p$ at each integer $l \ne 0$. Write $l = 2^r l'$ with $l'$ odd. In the product @eq:wvlt-iterate for $\hat\varphi$ the factor $m_0(2\pi\xi/2^{r + 1})$ has at $\xi = l$ the argument $\pi l'$, and there it has a zero of order at least $p$. The other factors are smooth.

Let $m < p$. The function $\sum_k (x - k)^m \varphi(x - k)$ has the period $1$. By @prop:psum-periodization-coefficients its Fourier coefficient of index $l$ is the transform of $x^m \varphi(x)$ at $l$. By @prop:ftr-derivative this is a multiple of the derivative of order $m$ of $\hat\varphi$ at $l$, so it is $0$ for $l \ne 0$. By @thm:fser-uniqueness
$$ \sum_{k \in \mathbb{Z}} (x - k)^m \, \varphi(x - k) = \mu_m , \qquad \mu_m = \int_{\mathbb{R}} x^m \varphi(x) \, dx , \quad \mu_0 = 1 , $$ {#eq:wvlt-constant-sums}
for almost every $x$. Now write $k = x - (x - k)$ and expand:
$$ \sum_k k^m \, \varphi(x - k) = \sum_{i=0}^m \binom mi x^{m - i} (-1)^i \mu_i = x^m + (\text{terms of lower degree}) . $$
So the linear map $\tilde q \mapsto \sum_k \tilde q(k) \varphi(x - k)$ sends polynomials of degree below $p$ to polynomials of the same degree, with the same first coefficient. Its matrix in the basis $1, x, \dots, x^{p - 1}$ is triangular with $1$ on the diagonal. So it has an inverse.

*3 implies 1.* Only finitely many terms of @eq:wvlt-polynomials are nonzero somewhere on the support of $\psi$. Each $\varphi(x - k)$ is in $V_0$ and $\psi$ is in $W_0$, so $\langle \psi, q \rangle = \sum_k \tilde q(k) \langle \psi, \varphi(\cdot - k) \rangle = 0$. For $q = x^m$ this is @eq:wvlt-moments up to a conjugate.
:::

For $p = 1$ the equation @eq:wvlt-constant-sums says $\sum_k \varphi(x - k) = 1$. This always holds here, because $m_0(\pi) = 0$ by @eq:wvlt-sum.

## Smooth functions have small coefficients

By @def:mcont-holder a function is Hölder of order $\alpha \le 1$ if $|f(x) - f(y)| \le K |x - y|^\alpha$. For $\alpha > 1$ let $m$ be the largest integer below $\alpha$. We call $f$ *Hölder of order* $\alpha$ with the constant $K$ if $f$ has $m$ continuous derivatives and $f^{(m)}$ is Hölder of order $\alpha - m$ with the constant $K$. For $\alpha = 2$ this holds if $|f''| \le K$.

::: theorem thm:wvlt-decay (Size of the coefficients) {lean="none: the decay of wavelet coefficients of Holder functions needs the vanishing moments and the decay of the wavelet, with a Taylor bound that has no short proof from Mathlib"}
Let $\psi$ have $p$ vanishing moments, and let $f$ be Hölder of order $\alpha \le p$ on $\mathbb{R}$ with the constant $K$. Then for all $j$ and $k$
$$ |\langle \psi_{j, k}, f \rangle| \le C \, 2^{-j(\alpha + 1/2)} , \qquad C = K \int_{\mathbb{R}} |y|^\alpha \, |\psi(y)| \, dy . $$ {#eq:wvlt-decay}
For given $j$ and $k$ it is enough that $f$ satisfies the condition on the shortest interval that contains $k 2^{-j}$ and the support of $\psi_{j, k}$.
:::

::: proof
Substitute $x = 2^{-j}(y + k)$:
$$ \langle \psi_{j, k}, f \rangle = 2^{-j/2} \int_{\mathbb{R}} \overline{\psi(y)} \, f\big( k 2^{-j} + 2^{-j} y \big) \, dy . $$
Let $T$ be the Taylor polynomial of $f$ of degree $m$ at the point $x_0 = k 2^{-j}$. By Taylor's theorem there is a point $z$ between $x_0$ and $x_0 + u$ with
$$ |f(x_0 + u) - T(u)| = \frac{|u|^m}{m!} \, \big| f^{(m)}(z) - f^{(m)}(x_0) \big| \le K |u|^\alpha . $$
For a complex $f$ the integral form of the remainder gives the same bound. Since $m < \alpha \le p$, the function $\psi$ is orthogonal to the polynomial $y \mapsto T(2^{-j} y)$. So we may subtract it under the integral. The rest is at most $2^{-j/2} \cdot K 2^{-j\alpha} \int |y|^\alpha |\psi(y)| \, dy$.
:::

So more vanishing moments mean smaller coefficients, but only as far as $f$ is smooth. A function with $p$ bounded derivatives gets the factor $2^{-p - 1/2}$ at each scale.

*At a jump.* Let $f$ be smooth except for a jump of height $c$ at $x_0$. Let $\psi$ live on an interval of length $D$, with a whole number $D$. At each scale at most $D$ of the functions $\psi_{j, k}$ have the point $x_0$ inside their support. For these, with $t = 2^j x_0 - k$,
$$ \langle \psi_{j, k}, f \rangle = c \, 2^{-j/2} \int_t^\infty \overline{\psi(y)} \, dy + O\big( 2^{-3j/2} \big) . $$ {#eq:wvlt-jump-size}
So the few coefficients at a jump fall only like $2^{-j/2}$, as in @eq:wvlt-jump-third for Haar. All others obey the theorem (@fig:wvlt-jump).

::: figure fig:wvlt-jump {fig=c6-wvlt-jump width=0.95}
Left: the function $\sin 2\pi x$ with a jump of height $1$ at $0.3$. Right: the largest coefficient of each scale for the four-tap wavelet, on a scale of powers of $2$. The upper points belong to the three wavelets that meet the jump. They stay below a line of slope $-\frac12$, by less than a factor $4$. The lower points belong to all others, and they lie on a line of slope $-\frac52$.
:::

::: example ex:wvlt-two-rates (The two rates in numbers)
For the four-tap wavelet $\int \psi = \int y \, \psi = 0$ and $\int y^2 \psi(y) \, dy = -\frac{\sqrt3}{8}$. So where $f$ is smooth, $|\langle \psi_{j, k}, f \rangle| \approx \frac{\sqrt3}{16} \, |f''| \, 2^{-5j/2}$. For $f = \sin 2\pi x$ the largest value of $|f''|$ is $4\pi^2$, which gives $4.274 \cdot 2^{-5j/2}$. At the scale $j = 10$ this is $1.3 \cdot 10^{-7}$. The largest coefficient at the jump in @fig:wvlt-jump is $4.4 \cdot 10^{-3}$ at this scale, more than $30000$ times as large.
:::

There is a partial converse. Suppose that $\psi$ itself is Hölder of an order greater than $\alpha$, that $\alpha < p$ is not an integer, and that $f$ is bounded and continuous. If @eq:wvlt-decay holds for all $j \ge 0$ and all $k$, with some constant $C$, then $f$ is Hölder of order $\alpha$ [@daubechies1992, Chapter 9]. We do not prove this. For the Fourier transform the size of the coefficients tells only about the smoothness of the whole function. Wavelet coefficients show in addition where the smooth parts are.

::: check chk:wvlt-moments
1. How many vanishing moments does the wavelet of the filter @eq:wvlt-four have?
2. A function has three bounded derivatives and $\psi$ has two vanishing moments. By which factor does the bound of the coefficients fall from one scale to the next?
3. A filter has $8$ taps. How many coefficients of each scale can meet one jump?
:::
