---
title: Nowhere differentiable functions
---

N1 built Takagi's function $T$ from sawtooth waves and proved that it has a derivative at no point (@def:fs-takagi, @thm:fs-takagi-nowhere). This section returns to the function of Weierstrass, which N1 drew but did not treat (@fig:fs-weierstrass-function). Then it shows with the theorem of Baire that such functions are not rare. In the complete space $C[0, 1]$, the functions with no derivative at any point form a residual set.

## Takagi's function again

Recall the proof for $T$. Let $s(x)$ be the distance from $x$ to the nearest integer. For a point $x_0$ and $n \ge 1$, let $u_n = j/2^n \le x_0 < (j + 1)/2^n = v_n$. The slope $D_n$ of the chord of $T$ over $[u_n, v_n]$ is a sum of $n$ terms $\pm 1$. In fact the $k$th term is $+1$ when the $(k+1)$th binary digit of $x_0$ is $0$, and $-1$ when it is $1$. So $D_n$ is the number of digits $0$ minus the number of digits $1$ among the first $n$ binary digits of $x_0$. It changes by $\pm 1$ at each step, so it has no limit, and by @lem:fs-straddle $T$ has no derivative at $x_0$.

@fig:baire-takagi-slopes shows this at $x_0 = \tfrac{3}{10} = 0.0100110011\ldots_2$. The slopes go $1, 0, 1, 2, 1, 0, 1, 2, \ldots$ and repeat with the period $4$ of the digits. They stay bounded, but they do not settle.

::: figure fig:baire-takagi-slopes {fig=n3-baire-takagi-slopes width=1}
Chords of Takagi's function that straddle $x_0 = \tfrac{3}{10}$. (a) The graph of $T$ near $x_0$, with the chords over $[u_n, v_n]$ for $n = 2, 3, 4, 5$, of slopes $0, 1, 2, 1$. (b) The slopes $D_n$ for $n = 1, \dots, 24$. They follow the binary digits of $x_0$ and repeat $1, 2, 1, 0$.
:::

## The function of Weierstrass

::: definition def:baire-weierstrass-function (Weierstrass function)
Let $0 < a < 1$ and $b > 1$. The **Weierstrass function** with the constants $a$ and $b$ is
$$ W(x) = \sum_{k=0}^\infty a^k \cos(b^k \pi x) , \qquad x \in \mathbb{R} . $$ {#eq:baire-weierstrass}
:::

::: lean def:baire-weierstrass-function
:::

The terms are continuous, and $|a^k \cos(b^k \pi x)| \le a^k$ with $\sum a^k < \infty$. So the series converges uniformly by the Weierstrass M-test (@thm:weierstrass-m-test), and $W$ is continuous. When $ab < 1$ the series of the derivatives, with the terms $-\pi (ab)^k \sin(b^k \pi x)$, also converges uniformly, and $W$ is differentiable at each point. The interesting case is $ab \ge 1$. Weierstrass proved in 1872 that $W$ has no derivative at any point when $b$ is an odd integer and $ab > 1 + \tfrac{3\pi}{2}$ [@duboisreymond1875]. We give his proof.

::: proposition prop:baire-weierstrass-function (Weierstrass's function has no derivative)
Let $0 < a < 1$, let $b$ be an odd integer, and let $ab > 1 + \tfrac{3\pi}{2}$. Then the function $W$ of @eq:baire-weierstrass is continuous on $\mathbb{R}$ and has a finite derivative at no point.
:::

::: proof
Fix $x$ and $m \ge 1$. Let $\alpha_m$ be the integer with $b^m x = \alpha_m + \xi_m$ and $-\tfrac12 \le \xi_m < \tfrac12$. Put
$$ y_m = \frac{\alpha_m - 1}{b^m} , \qquad z_m = \frac{\alpha_m + 1}{b^m} . $$
Then $x - y_m = (1 + \xi_m)/b^m$ and $z_m - x = (1 - \xi_m)/b^m$, and both lie between $1/(2b^m)$ and $3/(2b^m)$. So $y_m < x < z_m$, and $y_m \to x$ and $z_m \to x$.

Split the quotient at $y_m$ into the terms with $k < m$ and the terms with $k \ge m$:
$$ \frac{W(y_m) - W(x)}{y_m - x} = \sum_{k < m} a^k \frac{\cos(b^k \pi y_m) - \cos(b^k \pi x)}{y_m - x} + \sum_{k \ge m} a^k \frac{\cos(b^k \pi y_m) - \cos(b^k \pi x)}{y_m - x} = S_1 + S_2 . $$
By the mean value theorem (@thm:mean-value), $|\cos(b^k \pi y) - \cos(b^k \pi x)| \le b^k \pi |y - x|$. So
$$ |S_1| \le \pi \sum_{k < m} (ab)^k = \pi \frac{(ab)^m - 1}{ab - 1} < \frac{\pi (ab)^m}{ab - 1} . $$
For $k \ge m$ the number $b^{k-m}$ is odd. The number $b^k y_m = b^{k-m}(\alpha_m - 1)$ is an integer with the parity of $\alpha_m - 1$, so $\cos(b^k \pi y_m) = -(-1)^{\alpha_m}$. Also $b^k x = b^{k-m} \alpha_m + b^{k-m} \xi_m$, and the addition formula gives $\cos(b^k \pi x) = (-1)^{\alpha_m} \cos(b^{k-m} \pi \xi_m)$. Hence
$$ S_2 = (-1)^{\alpha_m} \sum_{k \ge m} a^k \, \frac{1 + \cos(b^{k-m} \pi \xi_m)}{x - y_m} . $$
Each term of the sum is at least $0$. The term with $k = m$ is at least $a^m b^m \cdot \tfrac23$, since $\cos(\pi \xi_m) \ge 0$ for $|\xi_m| \le \tfrac12$ and $x - y_m \le 3/(2b^m)$. So $S_2$ has the sign $(-1)^{\alpha_m}$, and $|S_2| \ge \tfrac23 (ab)^m$.

The same steps at $z_m$ give a quotient $S_1' + S_2'$ with $|S_1'| < \pi (ab)^m/(ab - 1)$, where $S_2'$ has the sign $-(-1)^{\alpha_m}$ and $|S_2'| \ge \tfrac23 (ab)^m$. Let $c = \tfrac23 - \pi/(ab - 1)$. The hypothesis $ab > 1 + \tfrac{3\pi}{2}$ says that $c > 0$. So
$$ (-1)^{\alpha_m} \frac{W(y_m) - W(x)}{y_m - x} > c \, (ab)^m , \qquad (-1)^{\alpha_m} \frac{W(z_m) - W(x)}{z_m - x} < -c \, (ab)^m . $$ {#eq:baire-weierstrass-quotients}
If $W$ had a finite derivative $L$ at $x$, both quotients would tend to $L$, and their difference would tend to $0$. By @eq:baire-weierstrass-quotients their difference has an absolute value above $2c (ab)^m \to \infty$. So $W$ has no finite derivative at $x$.
:::

For $a = \tfrac12$ the condition needs $b \ge 13$. In 1916 Hardy proved that $W$ has no finite derivative at any point whenever $0 < a < 1$, $b > 1$ and $ab \ge 1$ [@hardy1916]. His proof is longer. It covers the function $\sum 2^{-k} \cos(3^k \pi x)$ of the opening figure of the chapter, for which $ab = \tfrac32$.

## Most continuous functions have no derivative

Takagi and Weierstrass gave single examples. Banach and Mazurkiewicz showed in 1931 that the examples are typical [@banach1931; @mazurkiewicz1931]: in the complete space $C[0, 1]$ with the uniform distance, the functions with a derivative at some point form a meagre set. The proof bounds the difference quotients at one point. For $n \ge 1$ let
$$ E_n = \big\{ f \in C[0, 1] : \text{there is an } x \in [0, 1] \text{ with } |f(t) - f(x)| \le n |t - x| \text{ for all } t \in [0, 1] \big\} . $$ {#eq:baire-e-n}

::: theorem thm:baire-nowhere-differentiable (Most continuous functions are nowhere differentiable)
Each set $E_n$ is closed with an empty interior in $C[0, 1]$. Each function $f \in C[0, 1]$ that has a finite derivative at some point of $[0, 1]$, one-sided at the ends, lies in some $E_n$. So the functions with a finite derivative at no point form a residual set of $C[0, 1]$. In particular they are dense in $C[0, 1]$.
:::

::: proof
The set $E_n$ is closed. Let $f_k \in E_n$ with $\lVert f_k - f \rVert_\infty \to 0$, and let $x_k$ be a point for $f_k$ as in @eq:baire-e-n. The interval $[0, 1]$ is compact, so a subsequence $(x_{k_j})$ converges to some $x \in [0, 1]$ (@thm:cpt-sequential-equivalence). For each $t$,
$$ |f(t) - f(x)| \le 2 \lVert f - f_k \rVert_\infty + |f_k(t) - f_k(x_k)| + |f_k(x_k) - f_k(x)| \le 2 \lVert f - f_k \rVert_\infty + n |t - x_k| + n |x_k - x| . $$
Along the subsequence the right side tends to $n |t - x|$. So $f \in E_n$, with the point $x$.

The set $E_n$ has an empty interior. Let $f \in C[0, 1]$ and $\varepsilon > 0$. We find a $g \notin E_n$ with $\lVert g - f \rVert_\infty < \varepsilon$. By the Weierstrass approximation theorem (@thm:weierstrass-approximation) there is a polynomial $p$ with $\lVert f - p \rVert_\infty < \varepsilon/2$. Let $M = \max_{[0, 1]} |p'|$, and choose an integer $m$ with $\varepsilon m > n + M$. Let
$$ \varphi(t) = \varepsilon \, s(mt) , \qquad g = p + \varphi . $$
The sawtooth $\varphi$ has values in $[0, \varepsilon/2]$, so $\lVert g - f \rVert_\infty < \varepsilon$. On each interval $I = [\tfrac{i}{2m}, \tfrac{i+1}{2m}]$ it is linear with the slope $\pm \varepsilon m$. Let $x \in [0, 1]$, take such an interval $I$ that contains $x$, and let $t$ be the end of $I$ farther from $x$, so that $|t - x| \ge \tfrac{1}{4m} > 0$. By the mean value theorem $|p(t) - p(x)| \le M |t - x|$, so
$$ |g(t) - g(x)| \ge \varepsilon m |t - x| - M |t - x| > n |t - x| . $$
So no point $x$ satisfies the condition of @eq:baire-e-n for $g$, and $g \notin E_n$. @fig:baire-sawtooth shows such a $g$.

A function with a derivative lies in some $E_n$. Let $f$ have the finite derivative $f'(x)$ at $x$. There is a $\delta > 0$ with $|f(t) - f(x)| \le (|f'(x)| + 1) |t - x|$ for $|t - x| < \delta$. For $|t - x| \ge \delta$, $|f(t) - f(x)| \le 2 \lVert f \rVert_\infty \le (2 \lVert f \rVert_\infty / \delta) |t - x|$. So $f \in E_n$ for each integer $n \ge \max(|f'(x)| + 1, 2 \lVert f \rVert_\infty / \delta)$.

Each $E_n$ is closed with an empty interior, so it is nowhere dense, and $\bigcup_n E_n$ is meagre. The functions with a derivative at some point form a subset of this union, so they form a meagre set. Its complement is residual. The space $C[0, 1]$ is complete (@cor:cmpl-continuous-functions), so the residual set is dense by @cor:baire-category.
:::

::: figure fig:baire-sawtooth {fig=n3-baire-sawtooth width=0.7}
The step of the proof of @thm:baire-nowhere-differentiable with $p(t) = 0.2 + 1.2 t - t^2$ (dashed), $\varepsilon = 0.2$ and $m = 12$. The function $g = p + \varepsilon s(12 t)$ stays in the band of height $0.1$ above $p$. Its slopes are $\pm 2.4$ plus a slope of $p$ of size at most $1.2$, so each piece has a slope of size at least $1.2$.
:::

The theorem proves that nowhere differentiable functions exist, without a formula. It also says that each continuous function is a uniform limit of such functions. A picture of a typical continuous function looks like the graph of $W$, not like the graph of a polynomial.

## Difference quotients by computer

A program can show how the quotients grow. Let $Q_k(f, x)$ be the largest of $|f(x + h) - f(x)|/|h|$ over the steps $h = \pm i/2^{k+4}$ with $i = 8, \dots, 16$, so that $2^{-k-1} \le |h| \le 2^{-k}$. If $f'(x)$ exists, then $Q_k(f, x) \to |f'(x)|$. For a function in no $E_n$, the quotients $|f(t) - f(x)|/|t - x|$ are unbounded at each $x$, and $Q_k$ samples them at the scale $2^{-k}$.

::: algorithm alg:baire-difference-quotients (Largest difference quotients)
1. given a function $f$ that a program computes at dyadic points with an error bound, a dyadic point $x$, and scales $k_0 \le k_1$
2. compute $f(x)$ with an error bound $e_0$
3. for $k = k_0, \dots, k_1$
4. | set $Q_k = 0$ and $E_k = 0$
5. | for $i = 8, \dots, 16$ and $h = \pm i/2^{k+4}$
6. | | compute $f(x + h)$ with an error bound $e_h$
7. | | set $Q_k = \max(Q_k, |f(x + h) - f(x)|/|h|)$ and $E_k = \max(E_k, (e_0 + e_h)/|h|)$
8. return the numbers $Q_k$ with the error bounds $E_k$, and the slope of the least squares line through the points $(k, \log_2 Q_k)$
:::

The program computes $W$ at a dyadic point $x = J/2^M$ by the partial sums of @eq:baire-weierstrass. It stops when the tail bound $a^n/(1 - a)$ falls below a tolerance. The argument of $\cos(b^k \pi x)$ is large for large $k$, and a floating point product $b^k x$ would lose all its digits. So the program reduces $b^k x$ modulo $2$ exactly, as the integer $r$ with $0 \le r < 2^{M+1}$ for which $b^k x - r/2^M$ is an even integer, and multiplies $r$ by $b$ modulo $2^{M+1}$ at each step.

```go file=examples/N3/weierstrass/weierstrass.go region=terms
n := int64(1) << (x.M + 1) // b^k x = r / 2^M modulo 2
r := mod(x.J, n)
ak := 1.0
tail = 1 / (1 - a)
for tail > tol {
    sum += ak * math.Cos(math.Pi*math.Ldexp(float64(r), -int(x.M)))
    ak *= a
    tail = ak / (1 - a)
    r = mod(r*b, n)
}
```

Takagi's function at a dyadic point is a finite sum, and the program computes it exactly. The loop over the steps $h$ carries the error bound along with the largest quotient.

```go file=examples/N3/weierstrass/weierstrass.go region=quotients
for i := int64(8); i <= 16; i++ {
    h := Dyadic{i, k + 4}
    for _, y := range []Dyadic{x.Add(h), x.Add(h.Neg())} {
        fy, ey, err := f(y)
        if err != nil {
            return 0, 0, err
        }
        hf := h.Float()
        if d := math.Abs(fy-fx) / hf; d > q {
            q = d
        }
        e = max(e, (ex+ey)/hf)
    }
}
```

@fig:baire-difference-quotients shows the results for $k = 0, \dots, 40$ at the dyadic point $x$ with $46$ binary digits nearest to $\tfrac13$. For $W$ with $a = \tfrac12$ and $b = 3$ the quotients grow from $Q_4 \approx 18.9$ to $Q_{40} \approx 141631$, and the slope of $\log_2 Q_k$ is about $0.364$. The value $1 - \log 2/\log 3 \approx 0.369$ predicts it: $W$ satisfies $|W(x + h) - W(x)| \le C |h|^{\alpha}$ with $\alpha = \log 2/\log 3$ (@exr:baire-holder), so $Q_k \le C' \, 2^{k(1 - \alpha)}$. For Takagi's function at $0$ the quotients satisfy $k + 1 \le Q_k \le k + 3$. Near $\tfrac13$ they stay below $1.8$, though $T$ has no derivative at $\tfrac13$. There $T$ has its largest value $\tfrac23$, so the chords to the left rise and the chords to the right fall.

::: figure fig:baire-difference-quotients {fig=n3-baire-difference-quotients width=0.75}
The largest difference quotient $Q_k$ at the scale $2^{-k}$, as $\log_2 Q_k$ against $k$. Top: Weierstrass's function $\sum 2^{-j} \cos(3^j \pi x)$ near $\tfrac13$, with the dashed line of slope $1 - \log 2/\log 3$. Middle: Takagi's function at $0$, where $Q_k$ grows like $k$. Bottom: Takagi's function near $\tfrac13$, where $Q_k$ stays bounded.
:::

::: check chk:baire-nowhere
1. Find the first four binary digits of $\tfrac{5}{8}$ and the slopes $D_1, \dots, D_4$ of Takagi's function at $\tfrac58$.
2. For $a = \tfrac14$, which odd integers $b$ satisfy the condition of @prop:baire-weierstrass-function?
3. Does the function $|x - \tfrac12|$ lie in $E_1$? In which sets $E_n$ does $\sqrt{x}$ lie?
:::
