---
title: What a projection keeps
---

A map with @eq:dimr-jl keeps squared distances. It also keeps inner products, up to an error of $\varepsilon$ times the squared lengths. The tool is polarization: expanding $\lVert u \pm v \rVert^2 = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2$ gives $4\langle u, v \rangle = \lVert u + v \rVert^2 - \lVert u - v \rVert^2$.

::: proposition prop:dimr-inner-product (Inner products) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Let $f : \mathbb{R}^d \to \mathbb{R}^k$ be linear, let $0 < \varepsilon < 1$, and let $x, y \in \mathbb{R}^d$ with $\lVert x \rVert \le 1$ and $\lVert y \rVert \le 1$. Suppose that $(1 - \varepsilon)\lVert x \pm y \rVert^2 \le \lVert f(x \pm y) \rVert^2 \le (1 + \varepsilon)\lVert x \pm y \rVert^2$ for both signs. Then
$$ \bigl| \langle f(x), f(y) \rangle - \langle x, y \rangle \bigr|
    \le \frac{\varepsilon}{2}
    \bigl( \lVert x \rVert^2 + \lVert y \rVert^2 \bigr)
    \le \varepsilon . $$
:::

::: proof
By linearity $f(x \pm y) = f(x) \pm f(y)$, so polarization in $\mathbb{R}^k$ and the hypothesis give
$$ 4\langle f(x), f(y) \rangle
    = \lVert f(x + y) \rVert^2 - \lVert f(x - y) \rVert^2
    \le (1 + \varepsilon)\lVert x + y \rVert^2 - (1 - \varepsilon)\lVert
    x - y \rVert^2 . $$
The right side is $4\langle x, y \rangle + \varepsilon(\lVert x + y \rVert^2 + \lVert x - y \rVert^2)$, by polarization in $\mathbb{R}^d$. By the parallelogram law (@prop:parallelogram-law) the bracket is $2\lVert x \rVert^2 + 2\lVert y \rVert^2$. So $\langle f(x), f(y) \rangle - \langle x, y \rangle \le \frac{\varepsilon}{2}(\lVert x \rVert^2 + \lVert y \rVert^2)$. The lower bound follows in the same way from $(1 - \varepsilon)\lVert x + y \rVert^2 - (1 + \varepsilon)\lVert x - y \rVert^2$.
:::

@exr:dimr-sharp shows that the bound $\varepsilon$ is reached. To use the proposition for $n$ points $x_1, \dots, x_n$ of length at most $1$, apply @thm:dimr-jl to the $2n$ points $\pm x_i$. Their differences $x_i - x_j$ and $x_i + x_j = x_i - (-x_j)$ are all the vectors that the proposition needs. So $k \ge 4 \ln(2n)/D$ rows keep all inner products within $\pm\varepsilon$ with positive probability. For $n = 10^3$ this asks for $6516$, $1755$ and $365$ rows for $\varepsilon = 0.1$, $0.2$ and $0.5$. They also keep the squared lengths within the factors $1 \pm \varepsilon$, since $x_i - (-x_i) = 2x_i$.

So they keep angles as well. Let $x$ and $y$ be two of the points, of length $1$, at the angle $\theta$, so that $\cos\theta = \langle x, y \rangle$, and let $\theta'$ be the angle of $f(x)$ and $f(y)$. By the proposition, $\lvert \langle f(x), f(y) \rangle - \cos\theta \rvert \le \varepsilon$. The squared lengths of $f(x)$ and $f(y)$ lie in $[1 - \varepsilon, 1 + \varepsilon]$, so $N = \lVert f(x) \rVert \lVert f(y) \rVert$ lies in $[1 - \varepsilon, 1 + \varepsilon]$. Since $\cos\theta' - \cos\theta = (\langle f(x), f(y) \rangle - \cos\theta)/N + \cos\theta \, (1 - N)/N$,
$$ \lvert \cos\theta' - \cos\theta \rvert
    \le \frac{\varepsilon}{1 - \varepsilon}
    + \frac{\varepsilon}{1 - \varepsilon}
    = \frac{2\varepsilon}{1 - \varepsilon} . $$
Near $\theta = 0$ and $\theta = \pi$ the cosine is flat, and there a small change of the cosine can be a larger change of the angle.

The number of rows grows like $\ln n$ and like $1/\varepsilon^2$. With $k = \lceil 4 \ln n/D \rceil$ and the exact values of $D$, the table gives $k$ for three values of $\varepsilon$; the last two columns use $6 \ln n/D$, the bound of part 2 of @thm:dimr-jl. The program computes $4 \ln n/D$ in floating point; each value lies at least $0.06$ from an integer, so the rounding up is safe. @fig:dimr-k plots $k$ against $n$.

| $\varepsilon$ | $D$ | $n = 10^3$ | $n = 10^6$ | $n = 10^3$, part 2 | $n = 10^6$, part 2 |
| --- | --- | --- | --- | --- | --- |
| $0.1$ | $7/1500$ | $5921$ | $11842$ | $8882$ | $17763$ |
| $0.2$ | $13/750$ | $1595$ | $3189$ | $2392$ | $4783$ |
| $0.5$ | $1/12$ | $332$ | $664$ | $498$ | $995$ |

::: figure fig:dimr-k {fig=d15-dimr-k width=0.85}
The number $k = \lceil 4 \ln n/D \rceil$ of rows against the number $n$ of points, on a logarithmic scale for $n$, for $\varepsilon = 0.1$, $0.2$ and $0.5$. Each line is straight, since $k$ grows like $\ln n$. Dots mark the values at $n = 10^3$ and $n = 10^6$.
:::

Squaring $n$ doubles $\ln n$, and so it roughly doubles $k$. Halving $\varepsilon$ multiplies $k$ by about $4$. For $n = 1000$ and $\varepsilon = 0.1$ the map pays off only when $d$ is well above $6000$. The opening used only $300$ rows for $1000$ points, far fewer than the $1595$ rows that part 1 asks for at $\varepsilon = 0.2$. As in @ex:dimr-ten-points, one set of points may need fewer rows than the theorem asks for.

A projection helps to find the closest pair of $n$ points. Let $f$ satisfy @eq:dimr-jl, let $a, b$ be a closest pair of the points, and let $u, v$ be a pair whose images are closest. Then
$$ (1 - \varepsilon)\lVert u - v \rVert^2 \le \lVert f(u) - f(v) \rVert^2
    \le \lVert f(a) - f(b) \rVert^2
    \le (1 + \varepsilon)\lVert a - b \rVert^2 . $$
So $u, v$ is a closest pair up to the factor $\sqrt{(1 + \varepsilon)/(1 - \varepsilon)}$. A full search of the images computes $\binom{n}{2}$ distances in dimension $k$ instead of $d$.

::: check chk:dimr-keeps

1. Why does the proposition ask for both signs in $x \pm y$?
2. For $n = 10^6$ and $\varepsilon = 0.2$, how many rows does part 2 of @thm:dimr-jl ask for?
:::
