---
title: Stability
---

The linear differential equation $y''' + a y'' + b y' + c y = 0$ has the solutions $e^{\lambda t}$ for each root $\lambda$ of $p(z) = z^3 + a z^2 + b z + c$. All its solutions tend to $0$ as $t \to \infty$ exactly when all the roots have negative real parts. Engineers call such a polynomial stable. The argument principle decides stability from the values of $p$ on the imaginary axis, without computing the roots.

## The change of argument along the imaginary axis

::: proposition prop:argp-imaginary-axis (Argument along the imaginary axis) {lean="none: needs a continuous argument along the axis and a sum over the zeros; the proof is long"}
Let $p$ be a polynomial of degree $n$ with no zero on the imaginary axis, with $L$ zeros in the left half plane and $R$ zeros in the right half plane, counted with their orders. As $y$ runs from $-\infty$ to $\infty$, a continuous argument of $p(iy)$ increases by $\pi (L - R)$.
:::

::: proof
Write $p(z) = c \prod_j (z - z_j)$. The argument of a product is the sum of the arguments, so it is enough to treat one factor $iy - z_j$ with $z_j = x_j + i y_j$. Its real part is $-x_j$, which has a fixed sign. If $x_j < 0$, the point $iy - z_j$ moves upwards along the vertical line $\operatorname{Re} = -x_j > 0$, from the direction $-i$ to the direction $i$, and its argument increases by $\pi$. If $x_j > 0$, the line lies left of $0$, and the argument decreases by $\pi$.
:::

The proposition is the argument principle on the half disc $\{ |z| < \rho, \operatorname{Re} z < 0 \}$ in the limit $\rho \to \infty$: on the large half circle the argument of $p$ changes by about $n\pi$. So a polynomial of degree $n$ is stable when the argument of $p(iy)$ increases by $n \pi$, the largest possible value. The image of the imaginary axis must then turn counterclockwise around $0$ as fast as it can.

::: example ex:argp-two-cubics (A stable and an unstable cubic)
The cubic $p(z) = z^3 + 2z^2 + 2z + 1 = (z + 1)(z^2 + z + 1)$ has the zeros $-1$ and $(-1 \pm i\sqrt 3)/2$, all in the left half plane. On the axis, $p(iy) = (1 - 2y^2) + i (2y - y^3)$. The cubic $q(z) = z^3 + z^2 + z + 2$ has one zero near $-1.35$ and two zeros with the real part $0.18$. On the axis, $q(iy) = (2 - y^2) + i (y - y^3)$. @fig:argp-nyquist shows the two image curves. The argument of $p(iy)$ increases by $3\pi$ and that of $q(iy)$ by $\pi (1 - 2) = -\pi$.
:::

::: figure fig:argp-nyquist {fig=n5-argp-nyquist width=1}
(a) The curve $p(iy)$, $-1.6 \le y \le 1.6$, for the stable cubic $p(z) = z^3 + 2z^2 + 2z + 1$. It passes $0$ counterclockwise. (b) The curve $q(iy)$ for $q(z) = z^3 + z^2 + z + 2$, which has two zeros in the right half plane. It passes $0$ clockwise.
:::

For the stable cubic the zeros of the real part $1 - 2y^2$ and of the imaginary part $2y - y^3$ alternate along the axis: $y = 0$, $y^2 = 1/2$, $y^2 = 2$. Each time the curve crosses an axis, it moves on to the next quarter plane in the counterclockwise order. For $q$ the zeros $y^2 = 2$ of the real part and $y^2 = 1$ of the imaginary part come in the wrong order. For the cubic $z^3 + a z^2 + b z + c$ with real coefficients, the real part $c - a y^2$ vanishes at $y^2 = c/a$ and the imaginary part $by - y^3$ at $y = 0$ and $y^2 = b$. The right order needs $0 < c/a < b$, which gives the classical rule: the cubic is stable exactly when $a$, $b$ and $c$ are positive and $ab > c$.

## The criterion of Routh and Hurwitz

For a real polynomial $p(z) = a_0 z^n + a_1 z^{n - 1} + \dots + a_n$ with $a_0 > 0$, the Hurwitz matrix is the $n \times n$ matrix $H$ with the entries $h_{ij} = a_{2j - i}$, where $a_k = 0$ for $k < 0$ and $k > n$. For $n = 3$,
$$ H = \begin{pmatrix} a_1 & a_3 & 0 \\ a_0 & a_2 & 0 \\ 0 & a_1 & a_3 \end{pmatrix} . $$

::: theorem thm:argp-routh-hurwitz (Routh-Hurwitz criterion, stated) {lean="none: the criterion of Routh and Hurwitz is not in Mathlib; the book gives no proof"}
A real polynomial $p(z) = a_0 z^n + \dots + a_n$ with $a_0 > 0$ has all its zeros in the left half plane if and only if the leading principal minors $\Delta_1, \dots, \Delta_n$ of its Hurwitz matrix are all positive.
:::

For the cubic, $\Delta_1 = a_1$, $\Delta_2 = a_1 a_2 - a_0 a_3$ and $\Delta_3 = a_3 \Delta_2$. With $a_0 = 1$ the three conditions say $a_1 > 0$, $a_1 a_2 > a_3$ and $a_3 > 0$, the rule above. For $p$ in @ex:argp-two-cubics, $\Delta = (2, 3, 3)$; for $q$, $\Delta_2 = 1 - 2 < 0$. The proof counts the change of argument of $p(iy)$ through the zeros of its real and imaginary parts, with a Sturm sequence. The notes give the history.

## The Nyquist criterion

In a feedback loop, an amplifier with the gain $G(s)$, a rational function, feeds its output back into its input. The loop is stable when $1 + G$ has no zero in the closed right half plane. The argument principle on large half discs reduces this to a picture.

::: theorem thm:argp-nyquist (Nyquist criterion, stated) {lean="none: the criterion of Nyquist is not in Mathlib; the book gives no proof"}
Let $G$ be a rational function with no pole in $\operatorname{Re} s \ge 0$, with a finite limit at $\infty$ different from $-1$. Then $1 + G$ has no zero in $\operatorname{Re} s \ge 0$ if and only if the closed curve $G(iy)$, $-\infty \le y \le \infty$, does not pass through $-1$ and does not wind around $-1$.
:::

The curve $G(iy)$ is the frequency response of the open loop, which an engineer can measure without a formula for $G$.

::: check chk:argp-stability
1. Is $z^3 + 3z^2 + 3z + 1$ stable? Is $z^3 + z^2 + 2z + 3$?
2. Use @prop:argp-imaginary-axis to show that $z^2 + bz + c$ with real $b$ and $c$ is stable exactly when $b > 0$ and $c > 0$.
3. For which real $k$ is $z^3 + 2z^2 + 3z + k$ stable?
:::
