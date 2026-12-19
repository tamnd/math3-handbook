---
title: The Mandelbrot set
---

@rem:jul-one-cycle says that the orbit of $0$ governs $f_c$. The parameters split by the fate of that one orbit.

::: definition def:jul-mandelbrot (Mandelbrot set)
The **Mandelbrot set** is the set $M$ of parameters $c$ for which the orbit $0, c, c^2 + c, \ldots$ of $0$ under $f_c$ is bounded, that is $M = \{ c : 0 \in K_c \}$.
:::

$M$ lives in the plane of parameters, while each $K_c$ lives in the plane of the variable $z$. The escape test of @sec:jul-quadratic carries over with a radius that does not depend on $c$.

::: theorem thm:jul-mandelbrot-disc (M lies in a disc)
1. If $|c| > 2$, then $c \notin M$.
2. $c \in M$ if and only if $|f_c^n(0)| \le 2$ for all $n \ge 1$.
3. $M$ is compact.
:::

::: proof
1. Let $|c| > 2$, so the escape radius is $R = |c|$. Then $|f_c^2(0)| = |c^2 + c| \ge |c|(|c| - 1) > |c| = R$, and by @thm:jul-escape the orbit of $0$ is unbounded.
2. If $|c| \le 2$, then $R = 2$, and this is part 2 of @thm:jul-escape for $z = 0$. If $|c| > 2$, then $c \notin M$ by part 1, and $|f_c(0)| = |c| > 2$, so both sides are false.
3. For each $n$ the map $c \mapsto f_c^n(0)$ is a polynomial in $c$, so $\{ c : |f_c^n(0)| \le 2 \}$ is closed. By part 2, $M$ is the intersection of these sets, which is closed and lies in $D_2$, so it is compact.
:::

There is a second way to read the definition. Since $f(0) = c$ and $K_c$ is completely invariant (@thm:jul-invariant), $0 \in K_c$ exactly when $c \in K_c$. So $M$ is the set of $c$ that lie in their own filled Julia set. For $c = 1$ the orbit of $c$ is $1, 2, 5, 26, \ldots$, which escapes, while for $c = -2$ it is $-2, 2, 2, \ldots$, which stays bounded. So $1 \notin M$ and $-2 \in M$. The escape-time algorithm with $z = 0$, radius $2$ and the variable $c$ draws $M$. @fig:jul-mandelbrot shows the result. Its largest part is a heart shape with a cusp at $1/4$, and a disc is attached on its left.

::: figure fig:jul-mandelbrot {fig=n10-jul-mandelbrot panels=1 width=1.0}
The Mandelbrot set, the inside of $|f_c^{60}(0)| = 2$. The accent curves bound the main cardioid and the disc $|c + 1| < 1/4$. Marked: the cusp $1/4$, the point $-3/4$ where they touch, the tip $-2$, the airplane $-1.7549$ and the rabbit $-0.1226 + 0.7449 i$.
:::

::: definition def:jul-main-cardioid (Main cardioid)
The **main cardioid** is the set of $c = \lambda/2 - \lambda^2/4$ with $|\lambda| < 1$.
:::

::: proposition prop:jul-cardioid (Attracting fixed points)
$f_c$ has an attracting fixed point if and only if $c$ lies in the main cardioid. Its boundary is the curve $c = e^{it}/2 - e^{2it}/4$, which has a cusp at $c = 1/4$ and passes through $-3/4$ at $t = \pi$.
:::

::: proof
A fixed point $z$ has the multiplier $\lambda = 2z$. Since $z^2 - z + c = 0$, we get $c = z - z^2 = \lambda/2 - \lambda^2/4$. Conversely, for any $\lambda$ the point $z = \lambda/2$ is a fixed point of $f_c$ with $c = \lambda/2 - \lambda^2/4$, and its multiplier is $\lambda$. So $f_c$ has a fixed point of multiplier $\lambda$ exactly when $c = \lambda/2 - \lambda^2/4$, which proves the first claim. At $t = 0$ the curve passes $1/4$ with zero derivative, and at $t = \pi$ it gives $-1/2 - 1/4$.
:::

For $c$ in the cardioid, @rem:jul-one-cycle says that the orbit of $0$ tends to the attracting fixed point. So the main cardioid lies in $M$. This rests on Fatou's theorem, which is proved only in the last section of the chapter.

For period $2$ we divide out the fixed points:
$$ f^2(z) - z = (z^2 - z + c)(z^2 + z + c + 1) . $$
The roots $z_1, z_2$ of the second factor form the cycle of period $2$, and $z_1 z_2 = c + 1$. By @eq:jul-multiplier its multiplier is $4z_1 z_2 = 4(c + 1)$. So the cycle attracts exactly when $|c + 1| < 1/4$, a disc of radius $1/4$ that touches the cardioid at $-3/4$. As $c$ crosses $-3/4$ from the right along the real line, the fixed point loses its stability to the cycle of period $2$. This is the first period doubling of @sec:logi-period-doubling, seen in the complex plane.

The disc is one of many bulbs attached to the cardioid. At the point of the boundary where the fixed point has the multiplier $e^{2\pi i p/q}$, with $p/q$ in lowest terms, a bulb is attached in which $f_c$ has an attracting cycle of period $q$ [@douady1984]. The disc of period $2$ is the bulb $\frac12$, attached at $-3/4$, where the multiplier is $-1$. Each bulb has a centre, where $0$ lies on the cycle. The Go package finds the centres by Newton's method on $f_c^q(0) = 0$, and for each the argument of the multiplier $2\alpha$ of the repelling fixed point $\alpha$:

| bulb $p/q$ | centre $c$ | $\lvert 2\alpha \rvert$ | argument of $2\alpha$ in turns |
|---|---|---|---|
| $1/3$ | $-0.1226 + 0.7449 i$ | $1.107251$ | $0.333176$ |
| $1/4$ | $0.2823 + 0.5301 i$ | $1.061428$ | $0.249816$ |
| $1/5$ | $0.3795 + 0.3349 i$ | $1.039786$ | $0.199829$ |
| $2/5$ | $-0.5043 + 0.5628 i$ | $1.040016$ | $0.400016$ |

The argument stays close to $p/q$. In the Julia set of the centre, $q$ parts of $K_c$ meet at $\alpha$, and $f$ turns them by $p/q$ of a turn, as the three parts of the rabbit in @fig:jul-rabbit.

## The real line

::: proposition prop:jul-real-line (Real points of M)
$M \cap \mathbb{R} = [-2, \tfrac14]$.
:::

::: proof
Let $c > 1/4$ and $x_n = f^n(0)$. Then $x_{n+1} - x_n = (x_n - \frac12)^2 + c - \frac14 \ge c - \frac14$, so $x_n \ge n(c - \frac14) \to \infty$. Let $c < -2$. Then $c \notin M$ by @thm:jul-mandelbrot-disc. Let $-2 \le c \le 1/4$, and let $\beta = \frac12 + \sqrt{\frac14 - c}$, a real fixed point. For $|x| \le \beta$ we get $f(x) \le \beta^2 + c = \beta$ and $f(x) \ge c$. If $c \ge -1/2$, then $c \ge -\beta$ since $\beta \ge 1/2$. If $c < -1/2$, then $\beta \ge -c$ means $\frac14 - c \ge (c + \frac12)^2$, that is $c(c + 2) \le 0$, true for $-2 \le c < 0$. So $f$ maps $[-\beta, \beta]$ into itself, and the orbit of $0$ stays there.
:::

On the real line the quadratic family is the logistic family in other coordinates. The map $z = \mu(\frac12 - x)$ conjugates $f_\mu(x) = \mu x(1 - x)$ to $f_c$ with
$$ c = \frac{\mu}{2} - \frac{\mu^2}{4} , $$ {#eq:jul-logistic-parameter}
by the same computation as @eq:jul-logistic-chebyshev. The parameters $\mu = 1, 3, 1 + \sqrt6, 1 + \sqrt8, 4$ of the logistic family go to $c = 1/4, -3/4, -5/4, -7/4, -2$, and the end $\mu_\infty$ of the cascade (@eq:logi-mu-infinity) goes to $c = -1.401155$. @fig:jul-real shows the attractors of $f_c$ on the real line below the part of $M$ near it. The window of period $3$ opens at $c = -7/4$, and the airplane $-1.7549$ is its centre. The Go package finds the centres $c_k$ of the cascade, where $0$ has period $2^k$, by Newton's method, with $c_0 = 0$ and $c_1 = -1$:

| period | centre $c_k$ | $(c_{k-1} - c_{k-2})/(c_k - c_{k-1})$ |
|---|---|---|
| $4$ | $-1.3107026413$ | $3.218511$ |
| $8$ | $-1.3815474844$ | $4.385678$ |
| $16$ | $-1.3969453597$ | $4.600949$ |
| $32$ | $-1.4002530812$ | $4.655130$ |
| $64$ | $-1.4009619629$ | $4.666112$ |
| $128$ | $-1.4011138049$ | $4.668549$ |

The centres are the images under @eq:jul-logistic-parameter of the superstable parameters $s_k$ of @sec:logi-feigenbaum. The change of parameter is not affine, so the ratios differ from those for $s_k$ at first. Its derivative at $\mu_\infty$ is not $0$, so both sequences of ratios tend to Feigenbaum's constant of @thm:logi-feigenbaum.

::: figure fig:jul-real {fig=n10-jul-real panels=1 width=1.0}
Top: the part of $M$ with $|\operatorname{Im} c| \le 0.3$. Bottom, on the same axis: for $c \in [-2, 1/4]$, the last $1000$ points of the orbit of $0$ after $2000$ steps. Dashed: the fixed points $(1 \mp \sqrt{1 - 4c})/2$. Light lines: $c = -3/4$, $-5/4$, $-1.4012$ and $-7/4$.
:::

::: pitfall pit:jul-slow
The escape test for $M$ is one-sided: a point that has not escaped after $n_{\max}$ steps may still escape. Near the cusp and near $-3/4$ the escape is slow. The Go package and a check in $60$ digits agree that $c = 1/4 + \varepsilon$ escapes after $30$, $312$ and $3140$ steps for $\varepsilon = 10^{-2}, 10^{-4}, 10^{-6}$, and $c = -3/4 + \varepsilon i$ after $33$, $315$ and $3143$ steps for $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$. The counts grow like $\pi/\sqrt\varepsilon$ and $\pi/\varepsilon$ [@klebanoff2001]. A picture with $n_{\max} = 100$ counts all these points in $M$.
:::

The pitfall shows in estimates of the area of $M$. The function `Area` counts the cells of side $h$ whose centres pass the test, and adds the cells of the main cardioid and the disc of period $2$ for free. With $h = 0.0025$ it finds $1.5467$, $1.5103$ and $1.5068$ for $n_{\max} = 100, 10^3, 10^4$. The cells that differ from a neighbour cover $0.065$, so the grid error is larger than the last change. The exact area of $M$ is unknown, and no simple formula gives it.

::: check chk:jul-mandelbrot
1. Show that $c = -2$ and $c = i$ lie in $M$, by computing the orbit of $0$.
2. Find $\lambda$ with $c = \lambda/2 - \lambda^2/4$ for $c = 0$ and for $c = -3/4$.
3. Is $c = 1/2$ in $M$? How many steps does the orbit of $0$ need to leave $D_2$?
:::
