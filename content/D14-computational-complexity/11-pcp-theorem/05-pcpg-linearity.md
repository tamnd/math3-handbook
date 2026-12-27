---
title: Is this function linear?
---

To bring the alphabet back to a fixed size we need proofs that are read in a few bits. The first step is a test for one property. A table with $2^k$ bits is given. Does it belong to a linear function?

## Three questions

Let $k \geq 1$. The points are the words in $\mathbb{F}_2^k$, added in each coordinate modulo $2$. For $\alpha \in \mathbb{F}_2^k$ let $\alpha \cdot x = \alpha_1 x_1 + \dots + \alpha_k x_k$ in $\mathbb{F}_2$. A function $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$ is *linear* if $f(x) + f(y) = f(x + y)$ for all $x, y$. The linear functions are exactly the $2^k$ functions $x \mapsto \alpha \cdot x$: put $\alpha_i = f(e_i)$ for the word $e_i$ with a single $1$ at the place $i$, and add up. In particular a linear function has the value $0$ at $0$, so $x \mapsto \alpha \cdot x + 1$ is not linear.

The *distance* $\mathrm{dist}(f, g)$ of two functions is the part of the points at which they differ. If $\alpha \neq \beta$, then $\alpha \cdot x$ and $\beta \cdot x$ differ for exactly half of all $x$, since $(\alpha + \beta) \cdot x$ has the value $1$ for half of them. So two different linear functions have the distance $\frac12$. We write $\mathrm{dist}(f)$ for the distance from $f$ to a nearest linear function.

The [[linearity-test|**linearity test**]] chooses $x$ and $y$ independently and uniformly, reads $f(x)$, $f(y)$ and $f(x + y)$, and rejects if $f(x) + f(y) \neq f(x + y)$. It accepts linear functions always. How often does it reject a function that is far from all linear functions?

## Fourier coefficients

Write the values of $f$ as signs, $F(x) = (-1)^{f(x)}$, and put $\chi_\alpha(x) = (-1)^{\alpha \cdot x}$. The *Fourier coefficients* of $f$ are
$$ \hat f(\alpha) = \frac{1}{2^k} \sum_x F(x) \chi_\alpha(x) = 1 - 2 \, \mathrm{dist}(f, \alpha \cdot x) . $$ {#eq:pcpg-coefficient}
The second form holds because each point where the functions agree gives $+1$, and each other point gives $-1$. So the nearest linear function belongs to the greatest coefficient, and $\max_\alpha \hat f(\alpha) = 1 - 2 \, \mathrm{dist}(f)$.

For real functions on $\mathbb{F}_2^k$ use the inner product $\langle F, H \rangle = 2^{-k} \sum_x F(x) H(x)$. The functions $\chi_\alpha$ have length $1$. For $\alpha \neq \beta$ the function $\chi_\alpha \chi_\beta = \chi_{\alpha + \beta}$ takes the values $1$ and $-1$ equally often, so $\langle \chi_\alpha, \chi_\beta \rangle = 0$. There are $2^k$ of them, so they are an orthonormal basis, and the numbers $\hat f(\alpha) = \langle F, \chi_\alpha \rangle$ are the coordinates of $F$. By @prop:orth-parseval
$$ F = \sum_\alpha \hat f(\alpha) \chi_\alpha , \qquad \sum_\alpha \hat f(\alpha)^2 = \langle F, F \rangle = 1 . $$ {#eq:pcpg-parseval}

::: theorem thm:pcpg-blr (Blum, Luby and Rubinfeld) {lean="none: the test is not in Mathlib; an exercise has the sum of the squared coefficients in Lean"}
Let $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$, and let $\delta$ be the probability that the linearity test rejects $f$. Then
$$ 1 - 2 \delta = \sum_\alpha \hat f(\alpha)^3 , $$ {#eq:pcpg-cubes}
and $\mathrm{dist}(f) \leq \delta$.
:::

::: proof
The product $F(x) F(y) F(x + y)$ is $1$ if the test accepts and $-1$ if it rejects. So its mean over all $x$ and $y$ is $1 - 2\delta$. Insert @eq:pcpg-parseval for each factor and use $\chi_\gamma(x + y) = \chi_\gamma(x) \chi_\gamma(y)$. The mean becomes
$$ \sum_{\alpha, \beta, \gamma} \hat f(\alpha) \hat f(\beta) \hat f(\gamma) \, \langle \chi_\alpha, \chi_\gamma \rangle \langle \chi_\beta, \chi_\gamma \rangle . $$
Only the terms with $\alpha = \beta = \gamma$ remain. This is @eq:pcpg-cubes. Now
$$ 1 - 2\delta = \sum_\alpha \hat f(\alpha) \, \hat f(\alpha)^2 \leq \max_\alpha \hat f(\alpha) \cdot \sum_\alpha \hat f(\alpha)^2 = 1 - 2 \, \mathrm{dist}(f) . $$
:::

This is the [[blr-theorem|**Blum-Luby-Rubinfeld theorem**]]. The test comes from [@blumlubyrubinfeld1993], and the proof with Fourier coefficients from [@bellareetal1996]. It holds for every $f$. If the test rejects with probability at most $1$ in $20$, then one linear function agrees with $f$ on at least $95$ percent of the points, for each $k$.

In the program a table is a slice with $2^k$ bits, and a point $x$ is the number with the binary digits $x_1, x_2, \dots$, the lowest digit first. Then `x^y` is the sum of two points, and `OnesCount(alpha&x)&1` is $\alpha \cdot x$. The second function returns the integers $2^k \hat f(\alpha)$.

```go file=examples/D14/pcp/linearity.go region=linearity
// A function f from F_2^n to F_2 is a table with 2^n bits. The point x is the number with the binary
// digits x_1, x_2, ..., the lowest digit first. So the sum of two points is x ^ y.

// Rejections counts the pairs (x, y) for which the linearity test rejects f.
func Rejections(f []uint8) int {
    count := 0
    for x := range f {
        for y := range f {
            if f[x]^f[y] != f[x^y] {
                count++
            }
        }
    }
    return count
}

// Coefficients returns the sums of (-1)^(f(x) + alpha.x) over all x, one for each alpha. The sum for
// alpha is 2^n times the Fourier coefficient.
func Coefficients(f []uint8) []int {
    c := make([]int, len(f))
    for alpha := range c {
        for x, v := range f {
            c[alpha] += 1 - 2*(int(v)^bits.OnesCount(uint(alpha&x))&1)
        }
    }
    return c
}
```

::: example ex:pcpg-linearity (Two functions)
*The majority of three bits.* It is $1$ if at least two of the bits are $1$. The coefficients $\hat f(\alpha)$ are $\frac12$ for the three words $\alpha$ with a single $1$, $-\frac12$ for $\alpha = (1, 1, 1)$, and $0$ for the other four. So $1 - 2\delta = 3 \cdot \frac18 - \frac18 = \frac14$, and $\delta = 0.375$. The program counts $24$ of $64$ pairs. The distance is $\frac12 (1 - \frac12) = 0.25$: the function differs from $x_1$ at $2$ of $8$ points.

*The function $x_1 x_2 + x_3 x_4$.* All $16$ coefficients are $\pm \frac14$, ten of them positive and six negative. So $1 - 2 \delta = \frac{10 - 6}{64} = \frac1{16}$ and $\delta = 0.46875$, in the program $120$ of $256$ pairs. The distance is $0.375$, that is, $6$ of $16$ points.
:::

@fig:pcpg-linearity shows the pair $(\mathrm{dist}(f), \delta)$ for all $65\,536$ functions of four bits. The theorem says that no point lies below the straight line. The curve $\delta = 3 \eta - 6 \eta^2$ is another lower bound for a function at distance $\eta$, and @exr:pcpg-lower-curve proves it. The two bounds meet at $\eta = \frac13$.

::: figure fig:pcpg-linearity {fig=d14-pcpg-linearity width=0.9}
All functions of four bits: the distance to the linear functions and the probability of rejection. No point lies below the line or below the curve.
:::

## Correction

A table that is only near a linear function may have a false value at the place that we need. We can still find the right value.

::: lemma lem:pcpg-correct (Self-correction) {lean="none: two lines of counting"}
Let $\mathrm{dist}(f, \ell) \leq \eta$ for a linear function $\ell$. For each fixed $x$ and a uniform $z \in \mathbb{F}_2^k$, the equation $f(x + z) + f(z) = \ell(x)$ holds with probability at least $1 - 2 \eta$.
:::

::: proof
The points $z$ and $x + z$ are both uniform. So $f(z) \neq \ell(z)$ has probability at most $\eta$, and so has $f(x + z) \neq \ell(x + z)$. If neither happens, the sum is $\ell(x + z) + \ell(z) = \ell(x)$.
:::

The word "fixed" matters. A question at a uniform place finds a right value with probability at least $1 - \eta$ without any correction. But the next section asks at places of a special form, and there the table could be wrong each time.

::: check chk:pcpg-linearity
1. The test rejects $f$ for exactly one pair in four. What does the theorem say about the distance?
2. Compute $\delta$ and $\mathrm{dist}(f)$ for the constant function $f = 1$.
3. Why does @lem:pcpg-correct read two places and not the one place $x$?
:::
