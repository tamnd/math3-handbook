---
title: The trapezoidal rule and Simpson's rule
---

Most integrals have no formula. A Riemann sum (@def:riemann-integral) gives a number from finitely many values of $f$, but it converges slowly. For $\int_1^2 dx/x = \ln 2$ the left Riemann sum with $n$ equal parts has the error $2.5 \cdot 10^{-3}$ for $n = 100$ and $2.5 \cdot 10^{-4}$ for $n = 1000$: one more digit costs ten times as many values.

In this section $[a, b]$ is divided into $n$ panels of equal width $h = (b - a)/n$, with the nodes $x_k = a + kh$ and the values $f_k = f(x_k)$ for $k = 0, \ldots, n$.

::: definition def:trapezoidal-rule (Trapezoidal rule)
The **trapezoidal rule** with $n$ panels is
$$ T_n(f) = h \Bigl( \frac{f_0}{2} + f_1 + f_2 + \cdots + f_{n-1} + \frac{f_n}{2} \Bigr) . $$ {#eq:num-trapezoid}
:::

::: lean def:trapezoidal-rule
:::

On each panel the rule replaces $f$ by a chord, and the area under the chord is the trapezoid $h(f_{k-1} + f_k)/2$. For $f(x) = 1/x$ on $[1, 2]$,
$$ T_2 = \frac12 \Bigl( \frac12 + \frac23 + \frac14 \Bigr) = \frac{17}{24} = 0.70833 , \qquad T_4 = \frac{1171}{1680} = 0.69702 , $$
and $\ln 2 = 0.69315$. Both are too large, and @fig:num-trapezoid shows the reason: the graph of $1/x$ is convex, so each chord lies above it.

::: figure fig:num-trapezoid {fig=n1-trapezoid width=0.9}
The trapezoidal rule for $\int_1^2 dx/x$. (a) $T_2 = 17/24$. (b) $T_4 = 1171/1680$. The chords lie above the convex graph, so both sums are larger than $\ln 2$. (c) The weight $w(t) = (t - c)(t - d)/2$ of @lem:num-trapezoid-panel on one panel $[c, d]$: it is 0 at the ends and negative between them.
:::

The **midpoint rule** uses the value of $f$ at the midpoint of each panel instead of the values at its two ends,
$$ M_n(f) = h \sum_{k=1}^n f\bigl(a + (k - \tfrac12) h\bigr) , $$
and @exr:num-midpoint shows that for a convex $f$ it lies below the integral, while $T_n$ lies above it.

The error of one panel has an exact formula.

::: lemma lem:num-trapezoid-panel (The error on one panel)
Let $f''$ be continuous on $[c, d]$, put $h = d - c$ and $w(t) = (t - c)(t - d)/2$. Then
$$ \int_c^d f(t)\,dt - \frac{h}{2} \bigl( f(c) + f(d) \bigr) = \int_c^d w(t) f''(t)\,dt , \qquad \int_c^d w(t)\,dt = -\frac{h^3}{12} . $$
:::

::: proof
The weight has $w(c) = w(d) = 0$, $w'(t) = t - (c + d)/2$ and $w'' = 1$. Integration by parts (@thm:integration-by-parts) twice gives
$$ \int_c^d w f'' = \bigl[ w f' \bigr]_c^d - \int_c^d w' f' = -\bigl[ w' f \bigr]_c^d + \int_c^d f = -\frac{h}{2} \bigl( f(d) + f(c) \bigr) + \int_c^d f , $$
since $w'(d) = h/2$ and $w'(c) = -h/2$. For the second formula, substitute $t = c + sh$: $\int_c^d w = \tfrac{h^3}{2} \int_0^1 s(s - 1)\,ds = -\tfrac{h^3}{12}$.
:::

::: lean lem:num-trapezoid-panel
:::

::: theorem thm:trapezoidal-error (Error of the trapezoidal rule)
Let $f''$ be continuous on $[a, b]$ with $\lvert f''(x) \rvert \le M_2$ for all $x$. Then
$$ \Bigl\lvert T_n(f) - \int_a^b f \Bigr\rvert \le \frac{(b - a) h^2}{12} M_2 . $$ {#eq:num-trapezoid-error}
If $f'' \ge 0$ on $[a, b]$, then $T_n(f) \ge \int_a^b f$.
:::

::: proof
Apply @lem:num-trapezoid-panel to each panel and add. On each panel $w \le 0$, so $\lvert \int w f'' \rvert \le M_2 \int \lvert w \rvert = M_2 h^3/12$ by @thm:integral-properties. The $n$ panels give $n M_2 h^3/12 = (b - a) h^2 M_2/12$. If $f'' \ge 0$, each $\int w f''$ is at most 0, so the integral is at most $T_n(f)$.
:::

::: lean thm:trapezoidal-error
:::

The error is of the order $h^2$. For $1/x$ on $[1, 2]$ we have $f''(x) = 2/x^3 \le 2$, so the bound is $h^2/6$, and $n \ge 409$ panels make it smaller than $10^{-6}$.

::: algorithm alg:trapezoid (Trapezoidal rule)
1. given $f$, an interval $[a, b]$ and a number $n \ge 1$ of panels
2. set $h = (b - a)/n$ and $s = (f(a) + f(b))/2$
3. for $k = 1, \ldots, n - 1$
4. | add $f(a + kh)$ to $s$
5. return $h s$
:::

::: lean alg:trapezoid
:::

A parabola through three points does better than a chord. On the double panel $[c - h, c + h]$, let $q$ be the polynomial of degree at most 2 that agrees with $f$ at $c - h$, $c$ and $c + h$. A short computation (@exr:num-exactness) gives
$$ \int_{c-h}^{c+h} q(t)\,dt = \frac{h}{3} \bigl( f(c - h) + 4 f(c) + f(c + h) \bigr) . $$ {#eq:num-simpson-panel}
The right side is also exact for $f(t) = (t - c)^3$: both sides are 0, since the function is odd about $c$. So the formula is exact for all cubics. Adding over the double panels gives the next rule.

::: definition def:simpson-rule (Simpson's rule)
For an even number $n$ of panels, **Simpson's rule** is
$$ S_n(f) = \frac{h}{3} \bigl( f_0 + 4 f_1 + 2 f_2 + 4 f_3 + \cdots + 2 f_{n-2} + 4 f_{n-1} + f_n \bigr) , $$ {#eq:num-simpson}
with the weight 4 at the odd nodes and the weight 2 at the even nodes inside $(a, b)$.
:::

::: lean def:simpson-rule
:::

For $1/x$ on $[1, 2]$ with $n = 2$ and $h = \tfrac12$, $S_2 = \tfrac16 (1 + \tfrac83 + \tfrac12) = \tfrac{25}{36} = 0.69444$, with the error $1.3 \cdot 10^{-3}$ from three values of $f$. @fig:num-simpson draws the parabolas on a longer interval.

::: figure fig:num-simpson {fig=n1-simpson-parabolas width=0.85}
Simpson's rule for $\int_{1/2}^{5/2} dx/x = \ln 5 = 1.6094$. (a) One parabola through three points of the graph; it misses the graph by up to $0.24$, and $S_2 = 76/45 = 1.6889$. (b) Two parabolas; they miss the graph by less than $0.1$, and $S_4 = 1.6222$.
:::

::: theorem thm:simpson-error (Error of Simpson's rule)
Let $f$ have four derivatives on $[a, b]$, with $\lvert f^{(4)}(x) \rvert \le M_4$ for all $x$, and let $n$ be even. Then
$$ \Bigl\lvert S_n(f) - \int_a^b f \Bigr\rvert \le \frac{(b - a) h^4}{180} M_4 . $$ {#eq:num-simpson-error}
:::

::: proof
Take one double panel $[c - h, c + h]$, and for $0 \le t \le h$ put
$$ G(t) = \int_{c-t}^{c+t} f - \frac{t}{3} \bigl( f(c - t) + 4 f(c) + f(c + t) \bigr) . $$
Then $G(h)$ is the error of @eq:num-simpson-panel. Three differentiations, with @thm:ftc-first for the integral, give $G(0) = G'(0) = G''(0) = 0$ and
$$ G'''(t) = -\frac{t}{3} \bigl( f'''(c + t) - f'''(c - t) \bigr) . $$
By @thm:mean-value, $\lvert f'''(c + t) - f'''(c - t) \rvert \le 2t M_4$, so $\lvert G'''(t) \rvert \le \tfrac23 t^2 M_4$. Since $f'''$ is differentiable, $G'''$ is continuous, and @thm:ftc-second gives $G''(t) = \int_0^t G'''$, so $\lvert G''(t) \rvert \le \tfrac29 t^3 M_4$. Two more integrations give $\lvert G'(t) \rvert \le \tfrac1{18} t^4 M_4$ and $\lvert G(t) \rvert \le \tfrac1{90} t^5 M_4$. The $n/2$ double panels give at most $\tfrac{n}{2} \cdot \tfrac{h^5}{90} M_4 = \tfrac{(b - a) h^4}{180} M_4$.
:::

::: lean thm:simpson-error
:::

For $1/x$ on $[1, 2]$, $f^{(4)}(x) = 24/x^5 \le 24$, and the bound is $2h^4/15$. Already $n = 20$ makes it smaller than $10^{-6}$, against 409 panels for the trapezoidal rule. @exr:num-simpson-sharp shows that the constant $\tfrac1{180}$ cannot be made smaller.

::: algorithm alg:simpson (Simpson's rule)
1. given $f$, an interval $[a, b]$ and an even number $n \ge 2$ of panels
2. set $h = (b - a)/n$ and $s = f(a) + f(b)$
3. for $k = 1, \ldots, n - 1$
4. | add $4 f(a + kh)$ to $s$ if $k$ is odd, and $2 f(a + kh)$ if $k$ is even
5. return $h s/3$
:::

::: lean alg:simpson
:::

The Go function for the trapezoidal rule follows the algorithm.

```go file=examples/N1/quadrature/quadrature.go region=trapezoid
h := (b - a) / float64(n)
s := (f(a) + f(b)) / 2
for k := 1; k < n; k++ {
    s += f(a + float64(k)*h)
}
return h * s
```

For $\int_1^2 dx/x$ the test prints $n$, then $T_n$ and its error, then $S_n$ and its error:

```text
n=2  0.7083333333  1.5e-02  0.6944444444  1.3e-03
n=4  0.6970238095  3.9e-03  0.6932539683  1.1e-04
n=8  0.6941218504  9.7e-04  0.6931545307  7.4e-06
n=16  0.6933912022  2.4e-04  0.6931476528  4.7e-07
n=32  0.6932082083  6.1e-05  0.6931472103  3.0e-08
```

The errors fall by factors of about 4 and 16 in each line, as @fig:num-quadrature-errors shows.

::: figure fig:num-quadrature-errors {fig=n1-quadrature-errors width=0.7}
The errors of $T_n$ and $S_n$ for $\int_1^2 dx/x$, on a logarithmic scale, for $n$ from 1 to 128. The dashed lines are the bounds $h^2/6$ of @thm:trapezoidal-error and $2h^4/15$ of @thm:simpson-error. Each doubling of $n$ divides the trapezoidal error by about 4 and the Simpson error by about 16.
:::

::: pitfall pit:num-smoothness (The error bounds need derivatives)
The orders $h^2$ and $h^4$ come from bounds on $f''$ and $f^{(4)}$. For $\int_0^1 \sqrt x\,dx = \tfrac23$ the derivatives are unbounded near 0. The errors of $T_n$ for $n = 4, 16, 64$ are $-2.3 \cdot 10^{-2}$, $-3.1 \cdot 10^{-3}$, $-4.0 \cdot 10^{-4}$, and those of $S_n$ fall in the same way: the order is $h^{1.5}$ for both rules. A substitution such as $x = s^2$ often removes the problem.
:::

::: check chk:num-quadrature
1. Compute $T_2$ and $S_2$ for $\int_0^2 x^3\,dx = 4$. Which is exact, and why?
2. How many panels does @eq:num-trapezoid-error ask for to compute $\int_0^1 e^{-x^2}\,dx$ within $10^{-4}$? Use $\lvert f'' \rvert \le 2$ on $[0, 1]$.
3. Is $T_n(f) \ge \int_a^b f$ for $f(x) = \sin x$ on $[0, \pi]$?
:::
