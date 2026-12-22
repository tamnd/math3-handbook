---
title: Jensen's formula
---

A polynomial of degree $n$ grows like $|z|^n$ and has $n$ zeros. For entire functions the same link holds in a weaker form: many zeros force fast growth. Jensen's formula makes this exact. It is the [[mean-value-property]] for $\log |f|$, corrected by the zeros.

## The formula

For $|a| < r$ the Möbius map
$$ \beta_a(z) = \frac{r (z - a)}{r^2 - \bar a z} $$
has the zero $a$, the pole $r^2/\bar a$ outside the closed disc $\bar D(0, r)$, and modulus $1$ on the circle $|z| = r$. Indeed, for $|z| = r$ we have $r^2 = z \bar z$, so $r^2 - \bar a z = z (\bar z - \bar a)$, and $|r^2 - \bar a z| = r |z - a|$. For $r = 1$ these maps are the maps $\varphi_a$ of @eq:conf-phi.

::: theorem thm:ent-jensen (Jensen's formula)
Let $f$ be holomorphic on an open set that contains $\bar D(0, r)$, with $f(0) \ne 0$ and no zeros on the circle $|z| = r$. Let $a_1, \dots, a_N$ be the zeros of $f$ in $D(0, r)$, repeated by their orders. Then
$$ \log |f(0)| + \sum_{k=1}^{N} \log \frac{r}{|a_k|} = \frac{1}{2\pi} \int_0^{2\pi} \log |f(re^{it})| \, dt . $$ {#eq:ent-jensen}
:::

::: proof
Let $g = f / (\beta_{a_1} \cdots \beta_{a_N})$. Each zero of $f$ in the disc is cancelled by a zero of a factor $\beta_{a_k}$, so $g$ has removable singularities there (@prop:cif-factor). The poles of the $\beta_{a_k}$ give zeros of $g$ outside $\bar D(0, r)$. The circle is compact, so $g$ is holomorphic and has no zeros on a disc $D(0, R)$ with $R > r$. By @cor:cint-log-simply-connected, $g = e^{h}$ there, and $\log |g| = \operatorname{Re} h$ is harmonic. By the mean value theorem for harmonic functions (@thm:harm-mean-value),
$$ \log |g(0)| = \frac{1}{2\pi} \int_0^{2\pi} \log |g(re^{it})| \, dt = \frac{1}{2\pi} \int_0^{2\pi} \log |f(re^{it})| \, dt , $$
since $|\beta_{a_k}| = 1$ on the circle. At the centre, $|\beta_{a_k}(0)| = |a_k|/r$, so $\log |g(0)| = \log |f(0)| + \sum_k \log \frac{r}{|a_k|}$.
:::

::: lean thm:ent-jensen
:::

**Jensen's formula** @eq:ent-jensen also holds when $f$ has zeros on the circle, where the integral is improper but converges (@exr:ent-jensen-proof). For $f$ without zeros in the disc it is the mean value property of the harmonic function $\log |f|$. Each zero adds the positive term $\log(r/|a_k|)$ to the left side.

For a polynomial the formula reduces to one fact: the mean of $\log |z - a|$ over the circle $|z| = r$ is $\log \max(r, |a|)$. @fig:ent-jensen shows an example with two zeros inside the unit circle and one outside.

::: figure fig:ent-jensen {fig=n5-ent-jensen width=0.84 panels=2}
(a) The zeros $\frac{1}{2}$ and $-0.3i$ of $p(z) = (z - \frac{1}{2})(z + 0.3i)(z - 2)$ inside the unit circle, and the zero $2$ outside. (b) The function $\log |p(e^{it})|$ for $0 \le t \le 2\pi$, and its mean $\log 2 = 0.693$ (dashed). The left side of @eq:ent-jensen is $\log 0.3 + \log 2 + \log \frac{10}{3} = \log 2$.
:::

## Counting zeros

Let $n(t)$ be the number of zeros of $f$ in $D(0, t)$, counted with their orders. It is the [counting function]{.idx} of the zeros. A zero $a_k$ with $|a_k| < r$ is counted in $n(t)$ for $|a_k| < t < r$, so
$$ \int_0^r \frac{n(t)}{t} \, dt = \sum_{|a_k| < r} \int_{|a_k|}^{r} \frac{dt}{t} = \sum_{|a_k| < r} \log \frac{r}{|a_k|} . $$
Jensen's formula takes the form
$$ \int_0^r \frac{n(t)}{t} \, dt = \frac{1}{2\pi} \int_0^{2\pi} \log |f(re^{it})| \, dt - \log |f(0)| . $$ {#eq:ent-jensen-counting}
The right side is at most $\log M(r) - \log |f(0)|$, where $M(r) = \max_{|z| = r} |f(z)|$. So a bound on the growth of $f$ bounds the number of zeros. @sec:ent-order turns this into @prop:ent-zero-count.

In the same way, if $|f| \le 1$ on $\mathbb{D}$ and $f(0) \ne 0$, then @eq:ent-jensen gives $\sum_{|a_k| < r} \log \frac{r}{|a_k|} \le -\log |f(0)|$ for each $r < 1$. @sec:ent-blaschke uses this bound.

## Checking the formula

The trapezoid rule on $m$ equally spaced points of the circle computes the mean on the right of @eq:ent-jensen.

::: algorithm alg:ent-jensen (Both sides of Jensen's formula)
Input: a polynomial $p(z) = c \prod_k (z - a_k)$ with $c \ne 0$ and $p(0) \ne 0$, a radius $r$ with no root on the circle $|z| = r$, and a number $m$ of nodes.

1. For $j = 0, \dots, m - 1$ put $z_j = re^{2\pi ij/m}$. The mean is $\frac{1}{m} \sum_j \log |p(z_j)|$.
2. The left side is $\log |p(0)|$ plus $\log(r/|a_k|)$ for each root with $|a_k| < r$.
:::

```go file=examples/N5/products/products.go region=jensen
for k := 0; k < m; k++ {
    z := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(m))
    mean += math.Log(cmplx.Abs(p.Eval(z)))
}
mean /= float64(m)
right = math.Log(cmplx.Abs(p.Eval(0)))
for _, a := range p.Roots {
    if cmplx.Abs(a) < r {
        right += math.Log(r / cmplx.Abs(a))
    }
}
return mean, right, nil
```

For the polynomial of @fig:ent-jensen and $r = 1$, the errors of the mean are $9.9 \cdot 10^{-4}$, $1.9 \cdot 10^{-6}$ and $1.5 \cdot 10^{-11}$ for $m = 8$, $16$ and $32$. They fall like $2^{-m}$. The reason is the series $\log |e^{it} - a| = -\operatorname{Re} \sum_{k \ge 1} \frac{a^k e^{-ikt}}{k}$ for $|a| < 1$: the rule on $m$ nodes integrates the terms with $k < m$ exactly. The roots $\frac{1}{2}$ and $2$ both leave errors of the size $\frac{2^{-m}}{m}$.

::: check chk:ent-jensen
1. Check @eq:ent-jensen for $f(z) = z - a$ with $0 < |a| < r$.
2. Let $f$ be entire with $f(0) = 1$ and $|f(z)| \le e^{|z|}$. Show that $f$ has at most $er$ zeros in $D(0, r)$, for each $r > 0$. Hint: bound $\int_r^{er} \frac{n(t)}{t} \, dt$ below by $n(r)$.
3. Where in the proof of @thm:ent-jensen do we use that $f$ has no zeros on the circle?
:::
