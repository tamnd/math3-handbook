---
title: The symbol
---

For a function $f \in L^1(\mathbb{R})$ we write in this chapter
$$ \hat f(\omega) = \int_{-\infty}^\infty f(x) \, e^{i\omega x} \, dx , \qquad \omega \in \mathbb{R} . $$ {#eq:whop-transform}

::: remark rem:whop-transform (The transform of this chapter and the one of N8)
In N8 the transform is $\int f(x) e^{-2\pi i x \xi} \, dx$. It has the value $\hat f(\omega)$ of @eq:whop-transform at $\xi = -\frac{\omega}{2\pi}$. So each result of N8 holds here after this change of variable:

- $\hat f$ is continuous, $|\hat f(\omega)| \le \lVert f \rVert_1$, and $\hat f(\omega) \to 0$ as $\omega \to \pm\infty$ (@thm:ftr-riemann-lebesgue);
- $\widehat{f * g} = \hat f \, \hat g$ (@thm:ftr-convolution), and $\hat f = 0$ only for $f = 0$ almost everywhere (@cor:ftr-injective);
- if $\hat f \in L^1$, then $f(x) = \frac{1}{2\pi} \int \hat f(\omega) \, e^{-i\omega x} \, d\omega$ almost everywhere (@thm:ftr-inversion);
- for $f \in L^2$ we have $\int |f|^2 \, dx = \frac{1}{2\pi} \int |\hat f|^2 \, d\omega$ (@thm:plch-plancherel).

The sign in $e^{i\omega x}$ has one reason. If $f(x) = 0$ for $x < 0$, then $\hat f$ extends to a holomorphic function in the *upper* half-plane.
:::

Two transforms return again and again. For $\operatorname{Re} a > 0$
$$ f(x) = \begin{cases} e^{-ax} & (x > 0) \\ 0 & (x < 0) \end{cases} \ \text{ has } \ \hat f(\omega) = \frac{i}{\omega + ia} , \qquad f(x) = e^{-a|x|} \ \text{ has } \ \hat f(\omega) = \frac{2a}{\omega^2 + a^2} . $$ {#eq:whop-two-transforms}

## The operator and its symbol

A function on the half-line $(0, \infty)$ is extended by 0 to $\mathbb{R}$ when we need it on the whole line.

::: definition def:whop-operator (Wiener-Hopf operator and symbol) {lean="none: Mathlib has the convolution, but not its restriction to a half-line as an operator"}
Let $k \in L^1(\mathbb{R})$ and $1 \le p \le \infty$. The **Wiener-Hopf operator** with the kernel $k$ is the operator on $L^p(0, \infty)$ with
$$ W_\sigma u(x) = u(x) - \int_0^\infty k(x - y) \, u(y) \, dy , \qquad x > 0 . $$ {#eq:whop-operator}
The function
$$ \sigma(\omega) = 1 - \hat k(\omega) = 1 - \int_{-\infty}^\infty k(x) \, e^{i\omega x} \, dx $$ {#eq:whop-symbol}
is called the **symbol of a Wiener-Hopf operator**, here of $W_\sigma$. The equation $W_\sigma u = g$ is a *Wiener-Hopf equation*.
:::

The integral converges for almost every $x$, and $\lVert W_\sigma u \rVert_p \le (1 + \lVert k \rVert_1) \lVert u \rVert_p$ by Young's inequality (@prop:lsp-young-convolution). The symbol is continuous, and $\sigma(\omega) \to 1$ as $\omega \to \pm\infty$. We put $\sigma(\pm\infty) = 1$. By @cor:ftr-injective the symbol determines $k$, so the notation $W_\sigma$ is not ambiguous.

The same formula on the whole line defines an operator on $L^p(\mathbb{R})$, the *convolution operator*
$$ C_\sigma u = u - k * u . $$ {#eq:whop-convolution-operator}
It is much simpler than $W_\sigma$, because $\widehat{C_\sigma u} = \sigma \hat u$ for $u \in L^1(\mathbb{R})$. So we study it first.

## The algebra of the symbols

Let $\mathcal{W}$ be the set of the functions $\alpha + \hat f$ on $\mathbb{R}$ with $\alpha \in \mathbb{C}$ and $f \in L^1(\mathbb{R})$. The number $\alpha$ is the limit at $\pm\infty$, and then $\hat f$ determines $f$. So the norm
$$ \lVert \alpha + \hat f \rVert = |\alpha| + \lVert f \rVert_1 $$ {#eq:whop-norm}
is well defined. With this norm $\mathcal{W}$ is complete. The product of two elements is in $\mathcal{W}$, since $\hat f \hat g = \widehat{f * g}$, and the norm of the product is at most the product of the norms. So $\mathcal{W}$ is a commutative [[banach-algebra]] with the unit 1. As in @sec:volt-paley-wiener one can also write it as $\mathbb{C}\delta \oplus L^1(\mathbb{R})$. Also $|\tau(\omega)| \le \lVert \tau \rVert$ for $\tau \in \mathcal{W}$ and all $\omega$.

For $\tau = \alpha + \hat f$ in $\mathcal{W}$ let $C_\tau u = \alpha u + f * u$ on $L^p(\mathbb{R})$. By Young's inequality and Fubini's theorem
$$ \lVert C_\tau u \rVert_p \le \lVert \tau \rVert \, \lVert u \rVert_p , \qquad C_{\sigma\tau} = C_\sigma C_\tau . $$ {#eq:whop-convolution-product}

If $\sigma \in \mathcal{W}$ has a zero, then $\frac1\sigma$ is not a bounded function. The next theorem says that this is the only obstacle to an inverse in $\mathcal{W}$. For Fourier series the same is true by Wiener's lemma (@thm:gelf-wiener). The proof needs the list of all characters.

::: lemma lem:whop-characters (The characters) {lean="none: Mathlib does not have this algebra"}
The characters of $\mathcal{W}$ are the maps $\tau \mapsto \tau(\omega)$ with $\omega \in \mathbb{R}$, and the map $\alpha + \hat f \mapsto \alpha$, which is the value at $\pm\infty$.
:::

::: proof
These maps are characters. Let $\varphi$ be any character. The elements $\alpha + \hat f$ with $f = 0$ on $(-\infty, 0)$ form an algebra. It is the algebra $\mathcal{A}$ of @sec:volt-paley-wiener, and $\varphi$ is a character on it. By @lem:volt-characters there are two possibilities for such $f$. Either $\varphi(\hat f) = 0$ for all $f$, or there is a $z$ with $\operatorname{Re} z \ge 0$ and
$$ \varphi(\hat f) = \int_0^\infty f(x) \, e^{-zx} \, dx \quad \text{for all } f . $$
In the same way, for $f = 0$ on $(0, \infty)$ either $\varphi(\hat f) = 0$, or there is a $z'$ with $\operatorname{Re} z' \ge 0$ and $\varphi(\hat f) = \int_{-\infty}^0 f(x) \, e^{z' x} \, dx$.

Now we connect the two sides. Let $g(x) = e^{-x}$ for $x > 0$ and $h(x) = e^x$ for $x < 0$, and both 0 elsewhere. By @eq:whop-two-transforms
$$ \hat g(\omega) \, \hat h(\omega) = \frac{i}{\omega + i} \cdot \frac{-i}{\omega - i} = \frac{1}{\omega^2 + 1} = \tfrac12 \big( \hat g(\omega) + \hat h(\omega) \big) . $$
So the numbers $G = \varphi(\hat g)$ and $H = \varphi(\hat h)$ satisfy $GH = \frac12 (G + H)$. If one of them is 0, so is the other. But $G$ is 0 or $\frac{1}{1 + z} \ne 0$, and $H$ is 0 or $\frac{1}{1 + z'} \ne 0$. So $G = H = 0$ is the first possibility on both sides, and then $\varphi(\alpha + \hat f) = \alpha$. Otherwise we divide by $GH$ and get $2 = \frac1G + \frac1H = 2 + z + z'$. Since both real parts are $\ge 0$, both are 0, and $z = -i\omega$, $z' = i\omega$ with a real $\omega$. Then $\varphi(\hat f) = \int f(x) \, e^{i\omega x} \, dx$ for all $f \in L^1(\mathbb{R})$.
:::

::: theorem thm:whop-wiener (Wiener's theorem on the line) {lean="none: Mathlib does not have this algebra"}
Let $\alpha \ne 0$ and $f \in L^1(\mathbb{R})$, and let $\sigma = \alpha + \hat f$ have no zero on $\mathbb{R}$. Then there is a function $r \in L^1(\mathbb{R})$ with
$$ \frac{1}{\sigma(\omega)} = \frac1\alpha + \hat r(\omega) \qquad (\omega \in \mathbb{R}) . $$ {#eq:whop-wiener}
:::

::: proof
By @lem:whop-characters no character of $\mathcal{W}$ is 0 at $\sigma$. So $\sigma$ is invertible in $\mathcal{W}$ (@prop:gelf-maximal). The inverse is a function $\beta + \hat r$ with $\sigma \cdot (\beta + \hat r) = 1$, and the limit at $\infty$ gives $\alpha\beta = 1$.
:::

The theorem gives no formula and no bound for $\lVert r \rVert_1$. For a rational symbol, partial fractions give $r$.

::: example ex:whop-whole-line (The whole line for λ = 3/8)
Let $k(x) = \frac38 e^{-|x|}$. By @eq:whop-two-transforms $\hat k(\omega) = \frac{3/4}{\omega^2 + 1}$, so
$$ \sigma(\omega) = \frac{\omega^2 + \frac14}{\omega^2 + 1} , \qquad \frac{1}{\sigma(\omega)} = 1 + \frac{\frac34}{\omega^2 + \frac14} , \qquad r(x) = \tfrac34 e^{-|x|/2} . $$
The solution of $u - k * u = g$ on the whole line is
$$ u(x) = g(x) + \tfrac34 \int_{-\infty}^\infty e^{-|x-y|/2} \, g(y) \, dy . $$
For $g = 1$ this is $1 + \frac34 \cdot 4 = 4$. For $g = 1$ on $(0, \infty)$ and $g = 0$ on $(-\infty, 0)$ it is $4 - \frac32 e^{-x/2}$ for $x > 0$. This is not the solution $4 - 2e^{-x/2}$ of the half-line. On the whole line the particle can go to $x < 0$ and come back.
:::

## The equation on the whole line

What happens at a zero $\omega_0$ of $\sigma$? The wave $e^{-i\omega_0 x}$ is bounded, and $C_\sigma$ maps it to $\sigma(\omega_0) e^{-i\omega_0 x} = 0$. For $p < \infty$ the wave is not in $L^p(\mathbb{R})$. We cut it off slowly.

::: lemma lem:whop-almost-null (Almost null functions) {lean="none: rests on def:whop-operator"}
Let $\sigma(\omega_0) = 0$, let $\varphi \ne 0$ be a continuous function with compact support, and let $1 \le p \le \infty$. For $n \ge 1$ let
$$ v_n(x) = n^{-1/p} \, e^{-i\omega_0 x} \, \varphi \big( \tfrac xn \big) , $$
with $n^{-1/\infty} = 1$. Then $\lVert v_n \rVert_p = \lVert \varphi \rVert_p$ for all $n$, and $\lVert C_\sigma v_n \rVert_p \to 0$.
:::

::: proof
The substitution $x = ns$ gives the norm. Since $\int k(y) \, e^{i\omega_0 y} \, dy = 1$, we have
$$ C_\sigma v_n(x) = n^{-1/p} \, e^{-i\omega_0 x} \int_{-\infty}^\infty k(y) \, e^{i\omega_0 y} \Big( \varphi \big( \tfrac xn \big) - \varphi \big( \tfrac{x - y}{n} \big) \Big) \, dy . $$
Put $\tau_h \varphi(s) = \varphi(s - h)$, and let $w \in L^q(\mathbb{R})$ with $\frac1p + \frac1q = 1$. By Tonelli's theorem, Hölder's inequality and the same substitution
$$ \int |C_\sigma v_n| \, |w| \, dx \le \int |k(y)| \, \lVert \varphi - \tau_{y/n} \varphi \rVert_p \, dy \cdot \lVert w \rVert_q . $$
So the first factor on the right is a bound for $\lVert C_\sigma v_n \rVert_p$ (@prop:refl-holder-norm). The norm in the integral is at most $2 \lVert \varphi \rVert_p$, and for each $y$ it tends to 0. For $p < \infty$ this is @prop:lsp-translation, and for $p = \infty$ it holds because $\varphi$ is uniformly continuous. Dominated convergence gives the claim.
:::

::: proposition prop:whop-line (Solvability on the whole line) {lean="none: rests on thm:whop-wiener"}
Let $1 \le p \le \infty$ and $k \in L^1(\mathbb{R})$.

1. If $\sigma$ has no zero, then $C_\sigma$ is a bijection of $L^p(\mathbb{R})$. Its inverse is $C_{1/\sigma}$, that is, $u = g + r * g$ with the function $r$ of @eq:whop-wiener.
2. If $\sigma$ has a zero, then $C_\sigma$ is not onto. There is a $g \in L^p(\mathbb{R})$ for which $u - k * u = g$ has no solution in $L^p(\mathbb{R})$.
:::

::: proof
*Part 1.* By @thm:whop-wiener $\frac1\sigma \in \mathcal{W}$, and by @eq:whop-convolution-product $C_\sigma C_{1/\sigma} = C_{1/\sigma} C_\sigma = I$.

*Part 2.* Suppose that $C_\sigma$ is onto. By the open mapping theorem (@thm:omap-open-mapping) there is a constant $c$ such that each $g \in L^p(\mathbb{R})$ is $C_\sigma u$ with $\lVert u \rVert_p \le c \lVert g \rVert_p$. Let $q$ be the conjugate exponent, $\frac1p + \frac1q = 1$, and $v \in L^q(\mathbb{R})$. Fubini's theorem gives
$$ \int g v \, dx = \int (C_\sigma u) \, v \, dx = \int u \, (C_{\tilde\sigma} v) \, dx , \qquad \tilde\sigma(\omega) = \sigma(-\omega) , $$
because $\int \int k(x - y) \, u(y) \, v(x) \, dy \, dx = \int u(y) \int k(-(y - x)) \, v(x) \, dx \, dy$, and the kernel $k(-x)$ has the transform $\hat k(-\omega)$. So $\big| \int g v \, dx \big| \le c \lVert g \rVert_p \lVert C_{\tilde\sigma} v \rVert_q$ for all $g$. By @prop:refl-holder-norm this gives $\lVert v \rVert_q \le c \lVert C_{\tilde\sigma} v \rVert_q$ for each $v \in L^q(\mathbb{R})$.

But if $\sigma(\omega_0) = 0$, then $\tilde\sigma(-\omega_0) = 0$. By @lem:whop-almost-null there are functions $v_n$ with a fixed norm in $L^q$ and $\lVert C_{\tilde\sigma} v_n \rVert_q \to 0$. This is a contradiction.
:::

So on the whole line there is one question, "has $\sigma$ a zero?", and the answer is the same for all $p$. On the half-line this question is still the first one. @exr:whop-closed-range shows what goes wrong at a zero. But if $\sigma$ has no zero, a second question comes up, and it needs the curve of $\sigma$.

::: check chk:whop-symbol
1. Let $c$ be real, and let $k = c$ on $(0, 1)$ and $k = 0$ elsewhere. For which $c$ is the equation on the whole line solvable for each $g \in L^p(\mathbb{R})$?
2. Which kernel has the symbol $\frac{\omega - 2i}{\omega + i}$?
3. Let $\lVert k \rVert_1 < 1$. Prove part 1 of @prop:whop-line without Wiener's theorem, and write $r$ as a series.
:::
