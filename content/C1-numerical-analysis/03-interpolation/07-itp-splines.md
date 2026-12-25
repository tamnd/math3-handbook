---
title: Cubic splines
---

The data of @fig:itp-spline is a step: $0, 0, 0, 1, 1, 1, \frac{1}{2}, \frac{1}{2}$ at $x = 0, 1, \dots, 7$. The polynomial of degree 7 through it rises to $0.96$ between the first two points, where the data is flat. The broken line through the points has no such swings, and its error for smooth $f$ is at most $h^2 \lVert f'' \rVert_\infty/8$ by @eq:itp-error. But it has corners. A cubic spline keeps the low degree on each piece and removes the corners.

::: figure fig:itp-spline {fig=c1-itp-spline width=0.9}
Eight data points at $x = 0, \dots, 7$. Black: the interpolating polynomial of degree 7, with swings to $0.96$, $-0.36$ and $-0.29$ where the data is flat. Accent: the natural cubic spline through the same points, which stays between $-0.2$ and $1.2$.
:::

## Definition

::: definition def:itp-spline (Cubic spline)
Let $a = x_0 < x_1 < \dots < x_n = b$ be knots. A **cubic spline** on them is a function $s \in C^2[a, b]$ that is a polynomial of degree at most 3 on each $[x_i, x_{i + 1}]$. A **natural cubic spline** also has $s''(a) = s''(b) = 0$.
:::

::: lean def:itp-spline
:::

The name comes from the thin wooden ruler, the spline, that draftsmen bent through pegs; Schoenberg gave the mathematical definition [@schoenberg1946]. Count the conditions for an interpolating spline: $n$ cubics have $4n$ coefficients, and the values at the knots and the continuity of $s'$ and $s''$ at the $n - 1$ interior knots give $2n + 2(n - 1) = 4n - 2$ conditions. Two conditions remain, one at each end. The natural spline takes $s'' = 0$ there.

Let $h_i = x_{i + 1} - x_i$, let $d_i = (y_{i + 1} - y_i)/h_i$ be the slope of the chord, and let $M_i = s''(x_i)$ be the unknown second derivatives. On $[x_i, x_{i + 1}]$ the function $s''$ is linear, from $M_i$ to $M_{i + 1}$. Integrating twice and fitting the values $y_i, y_{i + 1}$ gives
$$ s(x) = M_i \frac{(x_{i + 1} - x)^3}{6 h_i} + M_{i + 1} \frac{(x - x_i)^3}{6 h_i} + \Bigl( \frac{y_i}{h_i} - \frac{M_i h_i}{6} \Bigr) (x_{i + 1} - x) + \Bigl( \frac{y_{i + 1}}{h_i} - \frac{M_{i + 1} h_i}{6} \Bigr) (x - x_i) . $$ {#eq:itp-spline-piece}
This $s$ is continuous with a continuous $s''$ for any $M_i$. The slope at $x_i$ from the right is $d_i - h_i (2 M_i + M_{i + 1})/6$ and from the left is $d_{i - 1} + h_{i - 1} (M_{i - 1} + 2 M_i)/6$. They agree when
$$ h_{i - 1} M_{i - 1} + 2 (h_{i - 1} + h_i) M_i + h_i M_{i + 1} = 6 (d_i - d_{i - 1}), \qquad i = 1, \dots, n - 1 . $$ {#eq:itp-spline-system}

::: proposition prop:itp-spline-system (The spline system) {lean="none: Mathlib has no splines, the piecewise cubic polynomials with two continuous derivatives"}
For any knots and values there is exactly one natural cubic spline $s$ with $s(x_i) = y_i$. Its second derivatives $M_1, \dots, M_{n - 1}$ solve @eq:itp-spline-system with $M_0 = M_n = 0$.
:::

::: proof
By the derivation above, $s$ is a natural interpolating spline exactly when its $M_i$ solve the system. The matrix of the system is tridiagonal, and in each row the diagonal entry $2(h_{i - 1} + h_i)$ is larger than the sum $h_{i - 1} + h_i$ of the other entries. Suppose $A M = 0$, and let $\lvert M_i \rvert$ be the largest. Row $i$ gives $2 (h_{i - 1} + h_i) \lvert M_i \rvert \le h_{i - 1} \lvert M_{i - 1} \rvert + h_i \lvert M_{i + 1} \rvert \le (h_{i - 1} + h_i) \lvert M_i \rvert$, so $M_i = 0$ and $M = 0$. So $A$ is nonsingular.
:::

Chapter 7 shows that Gaussian elimination needs no row exchanges for such a matrix and stays stable. For a tridiagonal matrix it costs $O(n)$ operations. The program sets up the rows of @eq:itp-spline-system and the natural end rows $M_0 = M_n = 0$:

```go file=examples/C1/interp/spline.go region=spline-natural
for i := 1; i < n; i++ { // row i: the slopes of the two pieces agree at x_i
    sub[i], dia[i], sup[i] = h[i-1], 2*(h[i-1]+h[i]), h[i]
    r[i] = 6 * ((y[i+1]-y[i])/h[i] - (y[i]-y[i-1])/h[i-1])
}
dia[0], dia[n] = 1, 1 // natural ends: M_0 = M_n = 0
```

For the knots $0, 1, 2, 3, 4$ and the values $0, 1, 0, 1, 0$ the example prints the $M_i$ and $s(0.5)$:

```text
[0 -4.285714285714286 5.142857142857142 -4.285714285714286 0]
0.7679
```

Here $d_i = \pm 1$, and the rows $4 M_1 + M_2 = -12$, $M_1 + 4 M_2 + M_3 = 12$, $M_2 + 4 M_3 = -12$ give $M_1 = M_3 = -\frac{30}{7}$ and $M_2 = \frac{36}{7}$.

## Other end conditions

If the slopes $s'(a) = f'(a)$ and $s'(b) = f'(b)$ are known, the clamped spline uses them. The slope formulas above give the end rows
$$ 2 h_0 M_0 + h_0 M_1 = 6 (d_0 - f'(a)), \qquad h_{n - 1} M_{n - 1} + 2 h_{n - 1} M_n = 6 (f'(b) - d_{n - 1}) , $$
and the system stays diagonally dominant. The `Spline` function takes a flag for this case. Without slopes, the not-a-knot condition asks that $s'''$ be continuous at $x_1$ and $x_{n - 1}$, so that the first two and the last two pieces are one cubic each. Both conditions reproduce every cubic, which the natural condition does not.

## Minimal curvature

The natural spline has a property that explains its name.

::: theorem thm:itp-holladay (Holladay's theorem) {lean="none: Mathlib has no splines, the piecewise cubic polynomials with two continuous derivatives"}
Let $s$ be the natural cubic spline with $s(x_i) = y_i$, $i = 0, \dots, n$, $n \ge 1$. For every $g \in C^2[a, b]$ with $g(x_i) = y_i$,
$$ \int_a^b s''(x)^2 \, dx \le \int_a^b g''(x)^2 \, dx , $$
with equality only for $g = s$ [@holladay1957].
:::

::: proof
Put $e = g - s$. Then $\int g''^2 = \int s''^2 + 2 \int s'' e'' + \int e''^2$, and it is enough to show $\int_a^b s'' e'' = 0$. Integrate by parts: $\int_a^b s'' e'' = \bigl[ s'' e' \bigr]_a^b - \int_a^b s''' e'$. The first term is $0$ since $s''(a) = s''(b) = 0$. On $(x_i, x_{i + 1})$ the function $s'''$ is a constant $c_i$, so the second term is $\sum_i c_i \bigl( e(x_{i + 1}) - e(x_i) \bigr) = 0$, since $e$ vanishes at the knots. Equality forces $\int e''^2 = 0$, so $e$ is linear with $n + 1 \ge 2$ zeros, and $e = 0$.
:::

For a thin beam, $\int s''^2$ is close to the bending energy, so the natural spline is the shape of least energy through the pegs. This is why the curve of @fig:itp-spline is calm.

## Error and a non-example

For $f \in C^4[a, b]$ the clamped spline satisfies
$$ \lVert f - s \rVert_\infty \le \frac{5}{384} h^4 \lVert f^{(4)} \rVert_\infty , \qquad h = \max_i h_i , $$
and the same holds for the not-a-knot spline with another constant [@deboor2001]. The tests of the package check the bound for $\sin$ on $[0, \pi]$. The order $h^4$ is that of cubic Hermite interpolation, but the spline needs only the values.

A non-example: piecewise cubic Hermite interpolation gives a $C^1$ function that is not always a spline. Take the values $0, 1, 1$ and the slopes $0, 0, 0$ at $0, 1, 2$. On $[0, 1]$ the cubic is $3x^2 - 2x^3$, with second derivative $-6$ at $x = 1$; on $[1, 2]$ it is the constant $1$, with second derivative $0$. The curvature jumps at $x = 1$.

::: pitfall pit:itp-natural-ends
The natural condition $s''(a) = s''(b) = 0$ is a guess. If $f''(a) \ne 0$, the natural spline has an error of order $h^2$ near the ends, and only order $h^4$ in the middle. Use clamped or not-a-knot ends when $f$ is smooth and not flat at the ends.
:::

::: check chk:itp-splines
1. Find the natural cubic spline through $(0, 0)$, $(1, 1)$, $(2, 2)$.
2. Is the function equal to $x^3$ on $[0, 1]$ and to $3x^2 - 3x + 1$ on $[1, 2]$ a cubic spline? Check $s$, $s'$ and $s''$ at $x = 1$.
3. Why does the natural spline of a cubic $f$ with $f''(a) \ne 0$ differ from $f$?
:::
