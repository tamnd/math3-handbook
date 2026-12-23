---
title: Chebyshev polynomials
---

The error formula of Chapter 3 (@thm:itp-error) contains the node polynomial $\ell(x) = (x - x_0) \cdots (x - x_n)$, a monic polynomial of degree $n + 1$. To make the bound small for every smooth $f$ we should choose the nodes so that $\lVert \ell \rVert_\infty$ is as small as possible. So we ask: which monic polynomial of degree $n$ has the least max norm on $[-1, 1]$? @fig:bap-monic compares two candidates of degree 5.

::: figure fig:bap-monic {fig=c1-bap-monic width=0.75}
Two monic polynomials of degree 5 on $[-1, 1]$. The polynomial $x(x^2 - 1)(x^2 - \frac{1}{4})$ with equally spaced zeros (black) reaches $0.1135$ near the ends. The polynomial $2^{-4} T_5$ (accent) stays between the dashed lines $\pm \frac{1}{16}$ and touches them at six points (dots), alternately.
:::

The answer is the second one, a scaled Chebyshev polynomial. N3 meets these polynomials in the proof of the Weierstrass theorem (@def:sw-chebyshev-polynomial); here we need their algebra.

## Definition and recurrence

::: definition def:bap-chebyshev-t (Chebyshev polynomials)
For $n \ge 0$ the Chebyshev polynomial $T_n$ is the function on $[-1, 1]$ with
$$ T_n(\cos \theta) = \cos n\theta \qquad (0 \le \theta \le \pi) . $$ {#eq:bap-chebyshev-t}
:::

::: lean def:bap-chebyshev-t
:::

So $T_0 = 1$ and $T_1 = x$. The identity $\cos (n + 1)\theta + \cos (n - 1)\theta = 2 \cos \theta \cos n\theta$ gives the recurrence
$$ T_{n + 1}(x) = 2x \, T_n(x) - T_{n - 1}(x) \qquad (n \ge 1) . $$ {#eq:bap-chebyshev-rec}
By induction $T_n$ is a polynomial of degree $n$ with leading coefficient $2^{n - 1}$ for $n \ge 1$, and $T_n$ is even or odd with $n$. The first ones are
$$ T_2 = 2x^2 - 1 , \qquad T_3 = 4x^3 - 3x , \qquad T_4 = 8x^4 - 8x^2 + 1 . $$
The recurrence is also the way to compute $T_0(x), \dots, T_n(x)$ at one point:

```go file=examples/C1/approx/approx.go region=chebyshev-recurrence
t := make([]float64, n+1)
t[0] = 1
if n > 0 {
    t[1] = x
}
for k := 1; k < n; k++ {
    t[k+1] = 2*x*t[k] - t[k-1]
}
return t
```

The test of the package checks $T_n(\cos \theta) = \cos n\theta$ to $10^{-13}$ for $n \le 20$ at five angles.

## Zeros, extrema and orthogonality

From @eq:bap-chebyshev-t, $T_n$ has the $n$ zeros
$$ \xi_j = \cos \frac{(2j - 1)\pi}{2n} \qquad (j = 1, \dots, n) , $$ {#eq:bap-chebyshev-zeros}
and on $[-1, 1]$ it takes its extreme values $\pm 1$ at the $n + 1$ points $\eta_j = \cos(j\pi/n)$, $j = 0, \dots, n$, with $T_n(\eta_j) = (-1)^{j}$. The $\eta_j$ are the Chebyshev points of Chapter 3 (@def:itp-chebyshev-points). @fig:bap-chebyshev-t shows $T_1, \dots, T_5$ with the zeros and extrema of $T_5$.

::: figure fig:bap-chebyshev-t {fig=c1-bap-chebyshev-t width=0.75}
The Chebyshev polynomials $T_1, \dots, T_4$ (grey) and $T_5$ (accent) on $[-1, 1]$. The hollow circles are the five zeros of $T_5$ and the dots its six extreme points, where it takes the values $\pm 1$ with alternating signs.
:::

The substitution $x = \cos \theta$, $dx = -\sin \theta \, d\theta$, turns the weight $(1 - x^2)^{-1/2}$ into $d\theta$:
$$ \int_{-1}^{1} \frac{T_j(x) T_k(x)}{\sqrt{1 - x^2}} \, dx = \int_0^{\pi} \cos j\theta \cos k\theta \, d\theta = \begin{cases} 0 , & j \ne k , \\ \pi/2 , & j = k \ge 1 , \\ \pi , & j = k = 0 . \end{cases} $$ {#eq:bap-chebyshev-orth}
So the $T_k$ are the orthogonal polynomials for the weight $(1 - x^2)^{-1/2}$ on $(-1, 1)$, and @eq:bap-chebyshev-rec is their three-term recurrence (@thm:bap-three-term) up to scaling. The zeros @eq:bap-chebyshev-zeros are real, simple and inside $(-1, 1)$, as @prop:bap-zeros-real predicts.

Outside $[-1, 1]$ the definition by cosines fails, but the polynomial is still defined. For $\lvert x \rvert \ge 1$,
$$ T_n(x) = \frac{1}{2} \Bigl( \bigl( x + \sqrt{x^2 - 1} \bigr)^{n} + \bigl( x - \sqrt{x^2 - 1} \bigr)^{n} \Bigr) , $$ {#eq:bap-chebyshev-outside}
since both sides satisfy the recurrence with the same $T_0$ and $T_1$. So $T_n(1.1) \approx \frac{1}{2} (1.558)^{n}$: outside the interval the polynomial grows exponentially. Chapter 8 uses this growth to bound the error of the conjugate gradient method.

## The minimal property

::: theorem thm:bap-chebyshev-minimal (Minimal property of Chebyshev polynomials) {lean="none: Mathlib has the Chebyshev polynomials, but not their minimal property in the maximum norm"}
Let $n \ge 1$. Every monic polynomial $p$ of degree $n$ satisfies
$$ \max_{-1 \le x \le 1} \lvert p(x) \rvert \ge 2^{1 - n} , $$
with equality for $p = 2^{1 - n} T_n$.
:::

::: proof
The polynomial $t = 2^{1 - n} T_n$ is monic and $\lVert t \rVert_\infty = 2^{1 - n}$. Suppose that a monic $p$ has $\lVert p \rVert_\infty < 2^{1 - n}$, and put $q = t - p$. Since both are monic, $\deg q \le n - 1$. At the extreme points, $t(\eta_j) = (-1)^{j} 2^{1 - n}$ and $\lvert p(\eta_j) \rvert < 2^{1 - n}$, so $q(\eta_j)$ is nonzero with the sign $(-1)^{j}$. The signs alternate at the $n + 1$ points $\eta_0 > \eta_1 > \dots > \eta_n$, so by the intermediate value theorem $q$ has a zero in each of the $n$ gaps. A polynomial of degree at most $n - 1$ with $n$ zeros is $0$, so $t = p$, which contradicts $\lVert p \rVert_\infty < \lVert t \rVert_\infty$.
:::

The theorem says that $2^{1 - n} T_n$ is a monic polynomial of least norm. It is the only one: @sec:bap-minimax shows that the best approximation in the max norm is unique, and $x^{n} - 2^{1 - n} T_n$ is the best approximation of $x^{n}$ from $\mathcal{P}_{n - 1}$. On an interval $[a, b]$ the substitution $x = \frac{a + b}{2} + \frac{b - a}{2} s$ gives the least norm $2 \bigl( \frac{b - a}{4} \bigr)^{n}$.

For the node polynomial, the theorem gives $\lVert \ell \rVert_\infty \ge 2^{-n}$ for any $n + 1$ nodes in $[-1, 1]$. Equality holds for the zeros of $T_{n + 1}$, where $\ell = 2^{-n} T_{n + 1}$. With these nodes @thm:itp-error gives
$$ \lVert f - p_n \rVert_\infty \le \frac{\lVert f^{(n + 1)} \rVert_\infty}{2^{n} (n + 1)!} , $$ {#eq:bap-chebyshev-nodes}
the best bound of this form. The extreme points $\eta_j$ of Chapter 3 give $\lVert \ell \rVert_\infty \le 2^{1 - n}$, at most a factor 2 worse, which costs at most one bit. For equispaced nodes $\lVert \ell \rVert_\infty$ is larger by a factor that grows exponentially with $n$; for $n = 4$ it is already $0.1135/0.0625 = 1.8$. A non-example: the theorem is about the max norm only. In the 2-norm on $[-1, 1]$ with $w = 1$ the monic polynomial of least norm is a multiple of the Legendre polynomial $P_n$, by @prop:bap-unique-2-norm.

::: pitfall pit:bap-chebyshev-leading
The polynomial $T_n$ itself is not monic: its leading coefficient is $2^{n - 1}$. The claim "$T_n$ is the smallest polynomial on $[-1, 1]$" is false as stated, since $\lVert T_n \rVert_\infty = 1$ and the zero polynomial is smaller. The minimal property compares monic polynomials, or, equivalently, polynomials with the same leading coefficient.
:::

::: check chk:bap-chebyshev
1. Compute $T_5$ from @eq:bap-chebyshev-rec and check $T_5(\cos \frac{\pi}{5}) = -1$.
2. What is the least value of $\lVert p \rVert_\infty$ on $[0, 2]$ over monic polynomials $p$ of degree 3?
3. Use @eq:bap-chebyshev-nodes to bound the error of interpolating $\sin$ in the 6 zeros of $T_6$ on $[-1, 1]$.
:::
