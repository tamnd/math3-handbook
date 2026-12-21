---
title: Weyl's equidistribution theorem
---

Section 4.1 counted the fractional parts of $n\sqrt2$ in an interval and found close to the fair share. This section turns the observation into a theorem. The tool is Fejér's theorem, which lets us test a sequence against the waves $e^{2\pi i k x}$ instead of against intervals. In this section functions have period $1$, and $x - \lfloor x \rfloor$ is the fractional part of $x$.

## The criterion

::: definition def:fwrk-uniform-distribution (Uniform distribution modulo 1)
A sequence $x_1, x_2, \dots$ of real numbers is uniformly distributed modulo $1$ if for all $0 \le a < b \le 1$,
$$ \lim_{N \to \infty} \frac{1}{N} \, \# \{ 1 \le n \le N : x_n - \lfloor x_n \rfloor \in [a, b) \} = b - a . $$
:::

Each interval gets the share of the terms that its length predicts. A periodic sequence never has this property, because its fractional parts take only finitely many values and an interval that avoids them gets no terms.

::: theorem thm:fwrk-weyl-criterion (Weyl's criterion)
For a sequence $x_1, x_2, \dots$ of real numbers the following are equivalent.

1. The sequence is uniformly distributed modulo $1$.
2. For every continuous $f : \mathbb{R} \to \mathbb{C}$ of period $1$, $\frac{1}{N} \sum_{n=1}^{N} f(x_n) \to \int_0^1 f(x) \, dx$.
3. For every integer $k \ne 0$, $\frac{1}{N} \sum_{n=1}^{N} e^{2\pi i k x_n} \to 0$.
:::

::: proof
Write $\operatorname{av}_N(f) = \frac{1}{N} \sum_{n \le N} f(x_n)$ and $I(f) = \int_0^1 f$. Both are linear in $f$, both are monotone for real $f$, and $|\operatorname{av}_N(f)| \le \sup |f|$ and $|I(f)| \le \sup |f|$.

(1) implies (2). It is enough to treat real $f$. For a function $s$ of period $1$ that is constant on each interval $[\frac{j}{m}, \frac{j+1}{m})$, condition (1) and linearity give $\operatorname{av}_N(s) \to I(s)$, since $s(x_n)$ depends only on $x_n - \lfloor x_n \rfloor$. Let $\varepsilon > 0$. The function $f$ is uniformly continuous on $[0, 1]$ by @thm:heine-cantor, and so on $\mathbb{R}$ by periodicity. Choose $m$ with $|f(x) - f(y)| < \varepsilon$ whenever $|x - y| \le \frac1m$, and let $s = f(\frac jm)$ on $[\frac jm, \frac{j+1}{m})$. Then $|f - s| < \varepsilon$ everywhere, so
$$ |\operatorname{av}_N(f) - I(f)| \le |\operatorname{av}_N(f - s)| + |\operatorname{av}_N(s) - I(s)| + |I(s - f)| < 2\varepsilon + |\operatorname{av}_N(s) - I(s)| . $$
The last term tends to $0$, and $\varepsilon$ was arbitrary.

(2) implies (3). Take $f(x) = e^{2\pi i k x}$, whose integral over $[0, 1]$ is $0$ for $k \ne 0$.

(3) implies (2). For a trigonometric polynomial $P(x) = \sum_{|k| \le K} a_k e^{2\pi i k x}$, condition (3) gives $\operatorname{av}_N(P) \to a_0 = I(P)$. Let $f$ be continuous with period $1$ and $\varepsilon > 0$. The function $g(\theta) = f(\theta/2\pi)$ is continuous on $\mathbb{T}$, and by @thm:fejr-fejer its Fejér means converge to $g$ uniformly. A Fejér mean of $g$ is a trigonometric polynomial in $\theta$. Substituting $\theta = 2\pi x$ gives a trigonometric polynomial $P$ with $|f - P| < \varepsilon$ everywhere. The estimate of the first step, with $P$ in place of $s$, finishes the proof.

(2) implies (1). Fix $0 \le a < b \le 1$ and $\varepsilon > 0$. The case $a = 0$, $b = 1$ is trivial, so let $b - a < 1$. Let $E$ be the set of points $x$ with $x - \lfloor x \rfloor \in [a, b)$, and $\chi$ its indicator function. Let $d_+(x)$ be the distance from $x$ to $E$, and $d_-(x)$ the distance from $x$ to the complement of the interior of $E$. Put
$$ g_+ = \max\Big(0, 1 - \frac{d_+}{\varepsilon}\Big) , \qquad g_- = \min\Big(1, \frac{d_-}{\varepsilon}\Big) . $$
Distance functions are continuous, and these have period $1$. Then $g_- \le \chi \le g_+$, $g_+ = 0$ at distance at least $\varepsilon$ from $E$, and $g_- = 1$ on $[a + \varepsilon, b - \varepsilon]$. So $I(g_+) \le b - a + 2\varepsilon$ and $I(g_-) \ge b - a - 2\varepsilon$. By monotonicity, $\operatorname{av}_N(g_-) \le \frac1N \# \{ n \le N : x_n \in E \} \le \operatorname{av}_N(g_+)$. Letting $N \to \infty$ and using (2) for $g_\pm$, every limit point of the middle term lies in $[b - a - 2\varepsilon, b - a + 2\varepsilon]$.
:::

The equivalence of (1) and (3) is **Weyl's criterion** [@weyl1916]. It replaces infinitely many intervals by countably many sums, and each sum can be estimated by algebra. The step from (3) to (2) is where Fourier analysis enters, through the density of trigonometric polynomials.

## Multiples of a number

::: theorem thm:fwrk-equidistribution (Equidistribution of multiples)
The sequence $x_n = n\alpha$ is uniformly distributed modulo $1$ exactly when $\alpha$ is irrational.
:::

::: proof
Let $\alpha$ be irrational and $k \ne 0$. Then $k\alpha$ is not an integer, so $q = e^{2\pi i k \alpha} \ne 1$. The geometric sum gives
$$ \Big| \frac1N \sum_{n=1}^{N} e^{2\pi i k n \alpha} \Big| = \frac{1}{N} \Big| q \, \frac{q^N - 1}{q - 1} \Big| \le \frac{2}{N |q - 1|} = \frac{1}{N |\sin \pi k \alpha|} , $$ {#eq:fwrk-geometric}
which tends to $0$. By @thm:fwrk-weyl-criterion the sequence is uniformly distributed. Let $\alpha = p/q$ with integers $p$ and $q \ge 1$. Then every fractional part $n\alpha - \lfloor n\alpha \rfloor$ is one of $0, \frac1q, \dots, \frac{q-1}{q}$. The interval $[\frac{1}{2q}, \frac1q)$ of length $\frac{1}{2q}$ contains none of them.
:::

The theorem was proved independently by Bohl, Sierpiński and Weyl in 1909 and 1910 [@bohl1909; @sierpinski1910]. For $\alpha = \sqrt2$ and $N = 1000$, the averages in (3) have the absolute values $0.00064$, $0.00190$ and $0.00131$ for $k = 1, 2, 3$. The bound @eq:fwrk-geometric gives $0.00104$, $0.00195$ and $0.00145$. The bound grows when $k\sqrt2$ is close to an integer: for $k = 12$, $12\sqrt2 = 16.97$, the average is $0.01062$ and the bound $0.01083$. Of the first $1000$ fractional parts, $501$ lie in $[0, \frac12)$, and of the first $10^6$ exactly $500002$.

Weyl proved much more in 1916. The following result is stated without proof.

::: proposition prop:fwrk-polynomial-sequences (Polynomial sequences)
Let $p(x) = a_d x^d + \dots + a_1 x + a_0$ have real coefficients, and let at least one of $a_1, \dots, a_d$ be irrational. Then $p(1), p(2), \dots$ is uniformly distributed modulo $1$ [@weyl1916].
:::

For $p(x) = \alpha x^2$ the averages in (3) are no longer geometric sums. The modern proof uses van der Corput's difference theorem [@kuipers1974, Chapter 1], which @exr:fwrk-squares applies.

::: algorithm alg:fwrk-equidistribution (Counts and Weyl sums of multiples)
1. input: a real $\alpha$, an interval $[a, b) \subset [0, 1)$, a length $N$ and a largest frequency $K$
2. $c \leftarrow 0$ and $S_k \leftarrow 0$ for $1 \le k \le K$
3. for $n = 1, \dots, N$: $x \leftarrow n\alpha - \lfloor n\alpha \rfloor$; if $a \le x < b$ then $c \leftarrow c + 1$; for each $k$, $S_k \leftarrow S_k + e^{2\pi i k x}$
4. return $c$ and $|S_k|/N$ for $1 \le k \le K$
:::

Rounding needs a word. In floating point, $n\sqrt2$ for $n \le 10^6$ is off by about $10^{-10}$, so a fractional part that close to $\frac12$ could be counted on the wrong side. The test of the package compares the count $500002$ with an exact integer count. The number $n\sqrt2$ has fractional part below $\frac12$ exactly when $\lfloor 2n\sqrt2 \rfloor$ is even, and $\lfloor 2n\sqrt2 \rfloor$ is the integer square root of $8n^2$.

```go file=examples/N8/heat/heat.go region=equidistribution
count := 0
sums := make([]complex128, k+1)
for n := 1; n <= length; n++ {
    x := float64(n) * alpha
    x -= math.Floor(x)
    if a <= x && x < b {
        count++
    }
    for j := 1; j <= k; j++ {
        sums[j] += cmplx.Exp(complex(0, 2*math.Pi*float64(j)*x))
    }
}
```

## First digits of powers of two

The powers $2, 4, 8, 16, 32, 64, 128, 256, 512, 1024$ begin with $1$ three times out of ten. Among the first $1000$ powers, $301$ begin with $1$.

::: corollary cor:fwrk-benford (First digits of powers of two)
For each digit $d \in \{1, \dots, 9\}$, the proportion of $n \le N$ for which $2^n$ begins with $d$ tends to $\log_{10}(1 + \frac1d)$ as $N \to \infty$.
:::

::: proof
The number $2^n$ begins with $d$ exactly when $d \cdot 10^m \le 2^n < (d + 1) 10^m$ for some integer $m \ge 0$. Taking logarithms, this says $\log_{10} d \le n \log_{10} 2 - m < \log_{10}(d + 1)$. Both ends lie in $[0, 1]$, so $n \log_{10} 2 - m \in [0, 1)$, which forces $m = \lfloor n \log_{10} 2 \rfloor$. So the condition is that the fractional part of $n \log_{10} 2$ lies in $[\log_{10} d, \log_{10}(d + 1))$. The number $\log_{10} 2$ is irrational. Indeed, $\log_{10} 2 = p/q$ with integers $p, q \ge 1$ would give $2^q = 10^p$, but $5$ divides $10^p$ and not $2^q$. By @thm:fwrk-equidistribution the proportion tends to $\log_{10}(d + 1) - \log_{10} d$.
:::

For $d = 1$ the limit is $\log_{10} 2 = 0.30103$, and for $d = 9$ it is $0.04576$. Benford found these proportions in twenty tables of data, from river areas to street addresses [@benford1938]. The law bears his name, and N10 returns to it. @fig:fwrk-digits shows the mechanism. The fractional parts of $n \log_{10} 2$ spread evenly over $[0, 1)$, and the digit $d$ owns an interval of length $\log_{10}(1 + \frac1d)$.

::: figure fig:fwrk-digits {fig=n8-fwrk-digits panels=2 width=1.0}
(a)~The fractional parts of $n \log_{10} 2$ for $n = 1, \dots, 60$ on $[0, 1)$, cut at the points $\log_{10} d$ into the intervals of the digits $1$ to $9$. (b)~The proportion of $n \le N$ for which $2^n$ begins with $1$, for $10 \le N \le 1000$ on a logarithmic scale, against the limit $0.30103$. It is $0.3$ at $N = 10$ and $N = 100$, and $0.301$ at $N = 1000$.
:::

::: check chk:fwrk-weyl
1. Why does the sequence $x_n = 0.1 n$ fail @def:fwrk-uniform-distribution? Find an interval that gets no terms.
2. Show that if $x_n$ is uniformly distributed modulo $1$, so is $x_n + c$ for every real $c$.
3. Which digit leads $2^n$ for the fractional part $0.50515$ of $5 \log_{10} 2$? Check with $2^5$.
:::
