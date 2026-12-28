---
title: The edge of a star
---

Light in the outer layers of a star is absorbed and emitted again many times. We take the edge of the star as flat, and we measure the depth $x$ below it in mean free paths. A light particle flies a distance $t$ with the density $e^{-t}$, in a random direction, and then it is absorbed. If $\mu$ is the cosine of the angle between the direction and the $x$-axis, then $\mu$ is uniform in $(-1, 1)$, and the depth changes by $\mu t$. The density of this change is
$$ k(x) = \tfrac12 \int_0^1 e^{-|x|/\mu} \, \frac{d\mu}{\mu} = \tfrac12 E_1(|x|) , \qquad E_1(x) = \int_1^\infty e^{-xs} \, \frac{ds}{s} . $$ {#eq:whop-milne-kernel}
Let $J(x)$ be the light that a thin layer at the depth $x$ absorbs. In equilibrium the layer emits as much as it absorbs. No light comes in from $x < 0$. So
$$ J(x) = \tfrac12 \int_0^\infty E_1(|x - y|) \, J(y) \, dy , \qquad x > 0 . $$ {#eq:whop-milne}
To find the solutions of this equation is the **Milne problem**. Milne wrote about the temperature in the outer layers of a star in 1921 [@milne1921].

Nothing is lost inside the star, since $\int k \, dx = \int_1^\infty \frac{ds}{s^2} = 1$. The transform of $k$ is a mean of the transforms @eq:whop-two-transforms:
$$ \hat k(\omega) = \int_1^\infty \frac{ds}{s^2 + \omega^2} = \frac{\arctan \omega}{\omega} , \qquad \sigma(\omega) = 1 - \frac{\arctan \omega}{\omega} = \frac{\omega^2}{3} - \frac{\omega^4}{5} + \cdots $$ {#eq:whop-milne-symbol}
So $\sigma$ has a double zero at $\omega = 0$, and @sec:whop-krein does not apply. On the whole line the constant 1 and the function $x$ satisfy $u = k * u$. We expect a solution on the half-line that looks like $x + q$ for large $x$. Which constant $q$ does the edge choose?

## The zero is taken out

The idea is to divide the symbol by $\frac{\omega^2}{\omega^2 + 1}$, which has the same double zero and the same limit at $\infty$. Let
$$ \sigma_1(\omega) = \frac{\omega^2 + 1}{\omega^2} \, \sigma(\omega) . $$ {#eq:whop-regular-symbol}

::: lemma lem:whop-milne-symbol (The symbol without the zero) {lean="none: rests on thm:whop-factorization"}
1. The function $\sigma_1$ is in $\mathcal{W}$ with the limit 1. It is positive on $\mathbb{R}$, $\sigma_1(0) = \frac13$, and its winding number is 0. So $\sigma_1(\omega) = \tau_+(\omega) \, \tau_+(-\omega)$ with $\tau_+, \frac{1}{\tau_+} \in \mathcal{W}_+$, and $\tau_+(0) = \frac{1}{\sqrt3}$.
2. There are numbers $0 < \delta < 1$ and $c_0 > 0$ such that $\sigma_1$ is holomorphic and bounded for $|\operatorname{Im} \omega| < \delta$, with $|\sigma_1| \ge c_0$ there.
3. Let $\frac{1}{\tau_+} = 1 + \hat\gamma$ with $\gamma \in L^1(0, \infty)$. Then $\gamma$ is real and $\int_0^\infty (1 + x) |\gamma(x)| \, dx < \infty$. There is a real even function $\ell$ with $\int (1 + |x|) |\ell(x)| \, dx < \infty$ and $\hat\ell = \log \sigma_1$, and
$$ \int_0^\infty x \, \gamma(x) \, dx = -\sqrt3 \int_0^\infty x \, \ell(x) \, dx . $$ {#eq:whop-gamma-moment}
:::

::: proof
*Part 1.* From @eq:whop-milne-symbol and $\int_1^\infty \frac{ds}{s^2} = 1$ we get
$$ \frac{\sigma(\omega)}{\omega^2} = \int_1^\infty \frac{1}{\omega^2} \Big( \frac{1}{s^2} - \frac{1}{s^2 + \omega^2} \Big) \, ds = \int_1^\infty \frac{ds}{s^2 (s^2 + \omega^2)} . $$
This is the transform of $K_2(x) = \frac12 \int_1^\infty e^{-|x|s} \, \frac{ds}{s^3}$, a positive function with $\int K_2 \, dx = \int_1^\infty \frac{ds}{s^4} = \frac13$. So $\sigma_1 = \sigma + \frac{\sigma}{\omega^2} = 1 - \hat k + \hat K_2$ is in $\mathcal{W}$. For $\omega \ne 0$ we have $\hat k(\omega) < \hat k(0) = 1$, so $\sigma_1 > 0$, and $\sigma_1(0) = \sigma(0) + \hat K_2(0) = \frac13$. The curve $\sigma_1(\mathbb{R})$ is on the positive real axis, so it does not go around 0. The rest is @thm:whop-factorization and @cor:whop-even.

*Part 2.* For $|\operatorname{Im} \omega| \le \frac12$ and $s \ge 1$ we have $|s^2 + \omega^2| = |s + i\omega| \, |s - i\omega| \ge (s - \frac12)^2 \ge \frac{s^2}{4}$. So the integrals for $\hat k$ and $\hat K_2$ converge uniformly there. Both functions are bounded and holomorphic for $|\operatorname{Im} \omega| < \frac12$. By dominated convergence they tend to 0 as $|\omega| \to \infty$ in this strip. So there is an $R$ with $|\sigma_1| \ge \frac12$ for $|\operatorname{Re} \omega| \ge R$ in the strip. On the segment $[-R, R]$ the continuous function $\sigma_1$ is positive. So $|\sigma_1|$ is at least a positive constant in a neighborhood of this segment, and a small $\delta$ is enough.

*Part 3.* Let $L = \log \sigma_1$, a smooth real even function on $\mathbb{R}$. For large $|\omega|$ we have $\hat k = O(|\omega|^{-1})$, and the first and the second derivative of $\hat k(\omega) = \frac{\arctan \omega}{\omega}$ are $O(\omega^{-2})$. The function $\hat K_2 = \frac{1 - \hat k}{\omega^2}$ and its derivatives are $O(\omega^{-2})$ too. So $L = O(|\omega|^{-1})$, and $L'$ and $L''$ are $O(\omega^{-2})$. All three are in $L^2(\mathbb{R})$. Let $\ell \in L^2$ be the function with $\hat\ell = L$. By @prop:tdis-sobolev-integer $(1 + x^2) \, \ell \in L^2$. The Cauchy-Schwarz inequality gives $(1 + |x|) \, \ell \in L^1$, because $\frac{1 + |x|}{1 + x^2} \in L^2$. Since $L$ is real and even, $\ell$ is real and even.

Let $\ell_+$ be the part of $\ell$ on $(0, \infty)$ and $\ell_-$ the part on $(-\infty, 0)$. As in Step 2 of the proof of @thm:whop-factorization, $\sigma_1 = e^{\hat\ell_-} e^{\hat\ell_+}$ is a factorization. By @prop:whop-unique-factors $\tau_+ = e^{\hat\ell_+}$. So
$$ 1 + \hat\gamma = e^{-\hat\ell_+} , \qquad \gamma = \sum_{n \ge 1} \frac{(-1)^n}{n!} \, \ell_+^{*n} , $$
where $\ell_+^{*n}$ is the convolution of $n$ factors $\ell_+$. In particular $\gamma$ is real. For functions on $(0, \infty)$ let $\lVert f \rVert_* = \int_0^\infty (1 + x) |f| \, dx$. Since $1 + x + y \le (1 + x)(1 + y)$, we have $\lVert f * g \rVert_* \le \lVert f \rVert_* \lVert g \rVert_*$. So $\lVert \gamma \rVert_* \le e^{\lVert \ell_+ \rVert_*} - 1 < \infty$. Hence $\hat\gamma$ and $\hat\ell_+$ have derivatives at 0, which are $i \int x \gamma \, dx$ and $i \int x \ell_+ \, dx$ (@prop:ftr-derivative). We differentiate $1 + \hat\gamma = e^{-\hat\ell_+}$ at 0 and use $e^{-\hat\ell_+(0)} = \frac{1}{\tau_+(0)} = \sqrt3$. This is @eq:whop-gamma-moment.
:::

## The solution of Milne's equation

The functions in the next theorem grow, so they have no transform on the real line. But $J(x) e^{-\eta x}$ is integrable for each $\eta > 0$. So $\hat J(\omega)$ exists in the upper half-plane, and we work in the narrow strip $0 < \operatorname{Im} \omega < \delta$.

::: theorem thm:whop-milne (Milne's equation) {lean="none: rests on lem:whop-milne-symbol"}
1. With the function $\gamma$ of @lem:whop-milne-symbol,
$$ J(x) = \frac{1}{\sqrt3} \Big( 1 + x + \int_0^x \gamma(t) \, (1 + x - t) \, dt \Big) $$ {#eq:whop-milne-solution}
is a continuous solution of @eq:whop-milne with $J(0) = \frac{1}{\sqrt3}$ and $|J(x)| \le c \, (1 + x)$.
2. Each measurable solution $u$ of @eq:whop-milne with $|u(x)| \le c \, (1 + x)$ is a multiple of $J$.
3. As $x \to \infty$, $J(x) = x + q + o(1)$ with
$$ q = \frac1\pi \int_0^{\pi/2} \Big( \frac{3}{\sin^2 x} - \frac{1}{1 - x \cot x} \Big) \, dx = \frac{6}{\pi^2} + \frac1\pi \int_0^{\pi/2} \Big( \frac{3}{x^2} - \frac{1}{1 - x \cot x} \Big) \, dx = 0.7104460\ldots $$ {#eq:whop-hopf-constant}
:::

The number $q$ is **Hopf's constant**.

::: proof
The plan: we extend the equation to $x < 0$, where the error is a function that decreases exponentially. In the strip this gives one equation between a function of the upper half-plane and one of the lower half-plane. For the uniqueness Liouville's theorem leaves one free constant. For the existence we read the equation in the other direction. For $q$ we compute a limit and then an integral.

*Step 1: the equation in the strip.* Let $u$ be measurable with $|u| \le c(1 + x)$ on $(0, \infty)$, and extend it by 0. Let $h = k * u - u$. For $x > 0$ we have $|h(x)| \le C(1 + x)$. For $x < 0$ we use $E_1(|x| + y) \le e^{-|x|} E_1(y)$, which holds because $(|x| + y)s \ge |x| + ys$ for $s \ge 1$. So
$$ |h(x)| = \Big| \int_0^\infty k(x - y) \, u(y) \, dy \Big| \le \frac{e^{-|x|}}{2} \int_0^\infty E_1(y) \, c(1 + y) \, dy = C e^{-|x|} , \qquad x < 0 . $$ {#eq:whop-milne-tail}
For $0 < \operatorname{Im} \omega < 1$ the functions $k$, $u$ and $h$ become integrable when we multiply them by $e^{i\omega x}$. So the convolution theorem gives $\hat h = \hat k \hat u - \hat u = -\sigma \hat u$, that is,
$$ \hat h(\omega) = -\frac{\omega^2}{\omega^2 + 1} \, \sigma_1(\omega) \, \hat u(\omega) , \qquad 0 < \operatorname{Im} \omega < \delta . $$ {#eq:whop-milne-strip}

*Step 2: the factors in the strip.* Put $\tau_-(\omega) = \tau_+(-\omega)$ for $\operatorname{Im} \omega \le 0$ and $\tau_-(\omega) = \frac{\sigma_1(\omega)}{\tau_+(\omega)}$ for $0 \le \operatorname{Im} \omega < \delta$. The two formulas agree on $\mathbb{R}$. As in the proof of @prop:whop-unique-factors, $\tau_-$ is holomorphic for $\operatorname{Im} \omega < \delta$. By part 2 of the lemma $\tau_-$ and $\frac{1}{\tau_-}$ are bounded there. The equation $\sigma_1 = \tau_- \tau_+$ holds in the whole strip.

*Step 3: uniqueness.* Let $u$ be a solution as in part 2. Then $h = 0$ for almost all $x > 0$. By @eq:whop-milne-tail $\hat h$ is holomorphic for $\operatorname{Im} \omega < 1$ and bounded for $\operatorname{Im} \omega \le \delta$. We write @eq:whop-milne-strip as
$$ \frac{\omega^2 \, \tau_+(\omega) \, \hat u(\omega)}{\omega + i} = -\frac{(\omega - i) \, \hat h(\omega)}{\tau_-(\omega)} . $$
The left side is holomorphic for $\operatorname{Im} \omega > 0$ and the right side for $\operatorname{Im} \omega < \delta$. So they define an entire function $E$. The right side is at most $C(1 + |\omega|)$. For $\operatorname{Im} \omega = \eta \ge \frac\delta2$ we have $|\hat u(\omega)| \le c \big( \frac1\eta + \frac{1}{\eta^2} \big) \le C$ and $\big| \frac{\omega^2}{\omega + i} \big| \le |\omega|$, so the left side is also at most $C(1 + |\omega|)$ there. Hence $E(\omega) = a_0 + a_1 \omega$ (@prop:cif-polynomial-growth). For $\omega = i\eta$ and $\eta \to \infty$ we have $\hat u(i\eta) \to 0$, so $\frac{E(i\eta)}{\eta} \to 0$ and $a_1 = 0$. Therefore
$$ \hat u(\omega) = a_0 \, \frac{\omega + i}{\omega^2 \, \tau_+(\omega)} \qquad (\operatorname{Im} \omega > 0) . $$
The transform on one line $\operatorname{Im} \omega = \eta$ determines $u(x) e^{-\eta x}$ (@cor:ftr-injective). So the solutions form a space of dimension at most 1.

*Step 4: existence.* The function $1 + x$ on $(0, \infty)$ has the transform $\frac i\omega - \frac{1}{\omega^2} = \frac{i(\omega + i)}{\omega^2}$ for $\operatorname{Im} \omega > 0$. The function $J$ of @eq:whop-milne-solution is $\frac{1}{\sqrt3}$ times the sum of $1 + x$ and its convolution with $\gamma$. So
$$ \hat J(\omega) = \frac{i(\omega + i)}{\sqrt3 \, \omega^2 \, \tau_+(\omega)} , \qquad |J(x)| \le \frac{1 + \lVert \gamma \rVert_1}{\sqrt3} \, (1 + x) , \qquad J(0) = \frac{1}{\sqrt3} , $$
and $J$ is continuous. Let $h = k * J - J$. By @eq:whop-milne-strip and Step 2
$$ \hat h(\omega) = -\frac{i}{\sqrt3} \cdot \frac{\tau_-(\omega)}{\omega - i} =: G(\omega) , \qquad 0 < \operatorname{Im} \omega < \delta . $$
On the real line $G$ is the transform of a function $h_1$ that is 0 on $(0, \infty)$, because $\frac{-i}{\omega - i}$ is the transform of $e^x$ on $(-\infty, 0)$ and $\tau_- \in \mathcal{W}_-$. The function $h_1$ is the convolution of $e^x$ on $(-\infty, 0)$ with an integrable function plus a multiple of $e^x$, so it is in $L^2$. By Step 1 the function $h(x) e^{-\eta x}$ with $0 < \eta < \delta$ is in $L^1 \cap L^2$. Its transform on $\mathbb{R}$ is $G(\omega + i\eta)$. We have $|G(\omega + i\eta)| \le \frac{C}{1 + |\omega|}$, so $G(\omega + i\eta) \to G(\omega)$ in $L^2$ as $\eta \to 0$. By Plancherel's theorem $h(x) e^{-\eta x} \to h_1(x)$ in $L^2$. It also tends to $h(x)$ for each $x$. So $h = h_1$ almost everywhere, and $h = 0$ almost everywhere on $(0, \infty)$. Since $h$ is continuous there, $J$ satisfies @eq:whop-milne for each $x > 0$.

*Step 5: the limit.* We have $1 + \int_0^\infty \gamma \, dt = \frac{1}{\tau_+(0)} = \sqrt3$. So @eq:whop-milne-solution says
$$ J(x) = 1 + x - \frac{1 + x}{\sqrt3} \int_x^\infty \gamma(t) \, dt - \frac{1}{\sqrt3} \int_0^x t \, \gamma(t) \, dt . $$
The third term is at most $\int_x^\infty (1 + t) |\gamma(t)| \, dt$ in size, and this tends to 0. So $J(x) = x + q + o(1)$, and by @eq:whop-gamma-moment
$$ q = 1 - \frac{1}{\sqrt3} \int_0^\infty t \, \gamma(t) \, dt = 1 + \int_0^\infty x \, \ell(x) \, dx . $$

*Step 6: the integral.* We use $\int_{-\infty}^\infty \frac{1 - \cos \omega x}{\omega^2} \, d\omega = \pi |x|$. Since $x \ell(x)$ is integrable and $\ell$ is even, Fubini's theorem gives
$$ \int_0^\infty x \, \ell \, dx = \tfrac12 \int_{-\infty}^\infty |x| \, \ell \, dx = \frac{1}{2\pi} \int_{-\infty}^\infty \frac{\hat\ell(0) - \hat\ell(\omega)}{\omega^2} \, d\omega = \frac1\pi \int_0^\infty \frac{L(0) - L(\omega)}{\omega^2} \, d\omega $$
with $L = \log \sigma_1$. We integrate by parts. The function $\frac{L(0) - L(\omega)}{\omega}$ is 0 at $\omega = 0$ and at $\infty$, so
$$ q = 1 - \frac1\pi \int_0^\infty \frac{L'(\omega)}{\omega} \, d\omega . $$
Now let $\omega = \tan x$. Then $\sigma_1 = \frac{1 - x \cot x}{\sin^2 x}$, and with $c = x \cot x$
$$ \frac{L'(\omega)}{\omega} \, d\omega = \cot x \left( \frac{\frac{x}{\sin^2 x} - \cot x}{1 - c} - 2 \cot x \right) dx . $$
Here $\cot x \big( \frac{x}{\sin^2 x} - \cot x \big) = \frac{c}{\sin^2 x} - \cot^2 x = 1 - \frac{1 - c}{\sin^2 x}$. So the right side is $\big( \frac{1}{1 - c} - \frac{3}{\sin^2 x} + 2 \big) \, dx$. The integral of 2 is $\pi$, and it cancels the 1 in the formula for $q$. This is the first formula in @eq:whop-hopf-constant. The second one follows from $\int_0^{\pi/2} \big( \frac{1}{\sin^2 x} - \frac{1}{x^2} \big) \, dx = \big[ \frac1x - \cot x \big]_0^{\pi/2} = \frac2\pi$. @alg:whop-hopf computes the value.
:::

The value of $q$ in the literature is 0.7104460896 [@deon2019].

## The numbers

We compute $q$ in two ways. One uses the formula of the theorem, and the other solves the equation numerically. For the second way put $J(x) = x + v(x)$. Then $v$ is bounded, and
$$ v(x) = \tfrac12 E_3(x) + \tfrac12 \int_0^\infty E_1(|x - y|) \, v(y) \, dy , \qquad E_n(x) = \int_1^\infty e^{-xs} \, \frac{ds}{s^n} . $$ {#eq:whop-milne-bounded}

::: algorithm alg:whop-hopf (Hopf's constant in two ways)
*First way: the integral.* Input: nothing. Output: $q$. The integrand of the second formula in @eq:whop-hopf-constant is smooth on $[0, \frac\pi2]$, with the value $\frac15$ at 0. Near 0 the program uses the power series $1 - x \cot x = \frac{x^2}{3} + \frac{x^4}{45} + \frac{2x^6}{945} + \cdots$, because a difference of large numbers loses digits. Then the rule of Gauss with 40 points on each of 4 pieces gives 0.710446089599.

```go file=examples/N24/wienerhopf/milne.go region=hopf
f := func(x float64) float64 {
    if x < 0.05 { // 3/x^2 - 1/(1 - x cot x) by its power series
        q := x * x
        v := 1.0/15 + 2*q/315 + q*q/1575
        return 3 * v / (1 + q*v)
    }
    return 3/(x*x) - 1/(1-x/math.Tan(x))
}
return 6/(math.Pi*math.Pi) + integrate(f, 0, math.Pi/2, 4)/math.Pi
```

*Second way: the equation itself.* The program solves @eq:whop-milne-bounded for $v$. Input: the right side $f = \frac12 E_3$, a length $L$ and a number $n$. Output: values of $v$ at the nodes $x_i = L (i/n)^2$. Take $v$ linear between the nodes and constant for $x > x_n = L$. The integrals of $E_1$ and of $s E_1$ over an interval are exact, and `moments` gives them. This makes a linear system for the $n + 1$ values.

```go file=examples/N24/wienerhopf/milne.go region=bounded
x = make([]float64, n+1)
for i := range x {
    x[i] = L * float64(i*i) / float64(n*n)
}
a, b := make([][]float64, n+1), make([]float64, n+1)
for i := range a {
    a[i] = make([]float64, n+1)
    for j := 0; j < n; j++ {
        m0, m1 := moments(x[j]-x[i], x[j+1]-x[i])
        w := (m1 - (x[j]-x[i])*m0) / (x[j+1] - x[j])
        a[i][j] -= m0 - w
        a[i][j+1] -= w
    }
    a[i][n] -= E(2, L-x[i]) / 2
    a[i][i]++
    b[i] = f(x[i])
}
return x, layers.Solve(a, b)
```

For $L = 20$ the last value $v(L)$ and the first value $v(0) = J(0)$ are as follows. The exact values are 0.710446 and $\frac{1}{\sqrt3} = 0.577350$.

| $n$ | 50 | 100 | 200 | 400 |
| --- | --- | --- | --- | --- |
| $v(L)$ | 0.709030 | 0.710084 | 0.710355 | 0.710423 |
| $v(0)$ | 0.576667 | 0.577176 | 0.577306 | 0.577339 |
:::

The equation @eq:whop-milne-bounded follows from $\frac12 \int_0^\infty E_1(|x - y|) \, y \, dy = x + \frac12 E_3(x)$. To see this, note that $k * x = x$ on the whole line. The integral over $y < 0$ adds $-\int_0^\infty k(x + t) \, t \, dt = -\frac12 E_3(x)$, and we leave it out here.

There is also a formula for $J$ at each $x$. With $H(\mu) = (1 + \mu) \big/ \tau_+(\frac i\mu)$ it says
$$ J(x) = x + q - \frac{1}{2\sqrt3} \int_0^1 \frac{e^{-x/\mu}}{H(\mu)} \cdot \frac{d\mu}{\big( 1 - \frac\mu2 \log \frac{1 + \mu}{1 - \mu} \big)^2 + \big( \frac{\pi\mu}{2} \big)^2} . $$ {#eq:whop-hopf-formula}
We state it without proof; see [@chevallier2007], equations (113) and (114). It comes from $\frac{1}{\tau_+}$ by moving the line of integration around the cut $\{-is : s \ge 1\}$ of $\sigma$. The function `J` of the package uses it for the next table and for @fig:whop-milne.

::: figure fig:whop-milne {fig=n24-whop-milne width=0.85}
The solution $J(x)$ of Milne's equation, and the line $x + q$. They are close already at the depth $x = 1$. The line is 0 at $x = -q$, a distance of 0.7104 mean free paths outside the star. At the edge $J(0) = \frac{1}{\sqrt3}$ is a little less than $q$.
:::

::: example ex:whop-atmosphere (The temperature of a gray atmosphere)
An atmosphere is *gray* if the absorption does not depend on the wavelength. In radiative equilibrium the light that a layer emits is proportional to $J(x)$. If each layer emits like a black body of its temperature $T$, this light is proportional to $T^4$. The law of Hopf is [@chevallier2007]
$$ T(x)^4 = \tfrac34 \, T_{\mathrm{eff}}^4 \, J(x) = \tfrac34 \, T_{\mathrm{eff}}^4 \, \big( x + q(x) \big) , \qquad q(x) = J(x) - x . $$
Here $T_{\mathrm{eff}}$ is the temperature of the black body that sends out the same total light.

| $x$ | 0 | 0.1 | 0.5 | 1 | 2 | 3 | 5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $J(x)$ | 0.5774 | 0.7279 | 1.1803 | 1.6985 | 2.7079 | 3.7098 | 5.7104 |
| $q(x)$ | 0.5774 | 0.6279 | 0.6803 | 0.6985 | 0.7079 | 0.7098 | 0.7104 |
| $T / T_{\mathrm{eff}}$ | 0.8112 | 0.8596 | 0.9700 | 1.0624 | 1.1938 | 1.2915 | 1.4386 |

At the edge $T = \big( \frac{\sqrt3}{4} \big)^{1/4} T_{\mathrm{eff}} = 0.8112 \, T_{\mathrm{eff}}$. The temperature is $T_{\mathrm{eff}}$ where $J(x) = \frac43$, at the depth $x = 0.6454$. If one replaces $q(x)$ by the constant $\frac23$, as Eddington did, this depth is $\frac23$, and the edge has the temperature $2^{-1/4} \, T_{\mathrm{eff}} = 0.8409 \, T_{\mathrm{eff}}$. Real stars are not gray, and this law is only a first approximation [@rutten2003].
:::

::: check chk:whop-milne
1. Why is $J = 1$ not a solution of @eq:whop-milne? What is the right side at $x = 0$ for $J = 1$?
2. Show that part 2 of @thm:whop-milne also holds for solutions with $|u(x)| \le c \, e^{\varepsilon x}$, if $0 < \varepsilon < \delta$. What changes in Steps 1 and 3?
3. Replace the kernel by $\frac12 e^{-|x|}$. Find $\sigma_1$, $\tau_+$, $\gamma$, $J$ and $q$ in this case.
:::
