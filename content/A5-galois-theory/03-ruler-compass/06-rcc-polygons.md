---
title: Regular polygons
---

The regular $n$-gon inscribed in the unit circle with one corner at 1 has the corners $1, \zeta, \zeta^2, \dots, \zeta^{n-1}$, where $\zeta = \zeta_n = e^{2\pi i/n}$. Once $\zeta$ is constructed, its powers are constructible by @prop:rcc-field, and so is every corner. So the regular $n$-gon is constructible exactly when $\zeta_n$ is a constructible number, or when $\cos(2\pi/n)$ is (@sec:rcc-trisect). The Greeks constructed the $n$-gons for $n = 3, 4, 5, 6, 8, 10, 15$ and all doublings of these. This section shows why the heptagon is missing from the list.

## The pentagon

::: proposition prop:rcc-pentagon (The cosine of 72 degrees)
$$ \cos 72^\circ = \frac{\sqrt 5 - 1}{4} . $$
So the regular pentagon is constructible.
:::

::: proof
Let $\zeta = e^{2\pi i/5}$. Since $\zeta^5 = 1$ and $\zeta \neq 1$, dividing $\zeta^5 - 1$ by $\zeta - 1$ gives $1 + \zeta + \zeta^2 + \zeta^3 + \zeta^4 = 0$. Put $\eta = \zeta + \zeta^4 = 2\cos 72^\circ$ and $\eta' = \zeta^2 + \zeta^3 = 2\cos 144^\circ$. Then $\eta + \eta' = -1$, and
$$ \eta\eta' = \zeta^3 + \zeta^4 + \zeta^6 + \zeta^7 = \zeta^3 + \zeta^4 + \zeta + \zeta^2 = -1 . $$
So $\eta$ and $\eta'$ are the roots of $x^2 + x - 1$, which are $\frac{-1 \pm \sqrt 5}{2}$. Since $\cos 72^\circ > 0$, $\eta = \frac{\sqrt 5 - 1}{2}$, and $\cos 72^\circ = \eta/2$.
:::

::: lean prop:rcc-pentagon
:::

The proof grouped the roots $\zeta^k$ in pairs and found a quadratic for the sums. Gauss turned this grouping into a method, and Chapter 7 uses it for the 17-gon. @fig:rcc-pentagon turns the formula into a construction.

::: figure fig:rcc-pentagon {fig=a5-rcc-pentagon width=0.75}
The pentagon from the formula. (1) The midpoint $M = -\frac12$ of 0 and $-1$. (2) The circle with centre $M$ through $i$ has radius $\frac{\sqrt 5}{2}$, and it meets the positive real axis at $\eta = \frac{\sqrt 5 - 1}{2}$. (3) The perpendicular to the real axis at $\eta/2 = \cos 72^\circ$ meets the unit circle at $\zeta$ and $\zeta^4$. (4) Arcs of length $\lvert\zeta - 1\rvert$ give the other corners.
:::

## The heptagon

::: proposition prop:rcc-heptagon (The heptagon is not constructible)
The number $2\cos(2\pi/7)$ is a root of $x^3 + x^2 - 2x - 1$, which is irreducible over $\mathbb{Q}$. So $\cos(2\pi/7)$ has degree 3, and the regular heptagon is not constructible.
:::

::: proof
Let $\zeta = e^{2\pi i/7}$, so $1 + \zeta + \dots + \zeta^6 = 0$. Put $\eta_1 = \zeta + \zeta^6$, $\eta_2 = \zeta^2 + \zeta^5$ and $\eta_3 = \zeta^3 + \zeta^4$. Then $\eta_k = 2\cos(2\pi k/7)$ and $\eta_1 + \eta_2 + \eta_3 = -1$. Multiplying out and reducing the exponents mod 7,
$$ \eta_1\eta_2 = \eta_1 + \eta_3, \qquad \eta_2\eta_3 = \eta_1 + \eta_2, \qquad \eta_1\eta_3 = \eta_2 + \eta_3 . $$
For example $\eta_1\eta_2 = \zeta^3 + \zeta^6 + \zeta^8 + \zeta^{11} = \zeta^3 + \zeta^6 + \zeta + \zeta^4$. The sum of the three products is $2(\eta_1 + \eta_2 + \eta_3) = -2$. Finally $\eta_1\eta_2\eta_3 = (\eta_1 + \eta_3)\eta_3 = \eta_2 + \eta_3 + \eta_3^2$, and $\eta_3^2 = \zeta^6 + 2 + \zeta^8 = \eta_1 + 2$. So the product is $\eta_1 + \eta_2 + \eta_3 + 2 = 1$. By Vieta's formulas (@eq:splf-vieta) the $\eta_k$ are the roots of
$$ x^3 + x^2 - 2x - 1 . $$
A rational root would be $\pm 1$, and these give $-1$ and $1$. So the cubic is irreducible by @thm:irrt-degree-three, and $\eta_1$ has degree 3. By @thm:rcc-wantzel, $\cos(2\pi/7) = \eta_1/2$ is not constructible.
:::

::: lean prop:rcc-heptagon
:::

@fig:rcc-heptagon shows the three numbers $\eta_k/2$ as the feet of vertical chords.

::: figure fig:rcc-heptagon {fig=a5-rcc-heptagon width=0.6}
The seven corners $\zeta^k$ of the regular heptagon on the unit circle. The chord from $\zeta^k$ to $\zeta^{7-k}$ is vertical and meets the real axis at $\cos(2\pi k/7) = \eta_k/2$. The three numbers $\eta_1, \eta_2, \eta_3$ are the roots of the irreducible cubic $x^3 + x^2 - 2x - 1$.
:::

## Fermat primes and the theorem of Gauss

For which $n$ is the regular $n$-gon constructible? The degree of $\zeta_n$ decides, and for a prime power it is known.

::: lemma lem:rcc-prime-power (The degree of a root of unity of prime power order)
Let $p$ be a prime, $a \geq 1$, and $\zeta = e^{2\pi i/p^a}$. Then $\zeta$ has degree $p^{a-1}(p - 1)$ over $\mathbb{Q}$.
:::

::: proof
Let $y = x^{p^{a-1}}$ and
$$ \Phi(x) = \frac{x^{p^a} - 1}{x^{p^{a-1}} - 1} = 1 + y + y^2 + \dots + y^{p-1} , $$
a monic polynomial in $\mathbb{Z}[x]$ of degree $p^{a-1}(p - 1)$. Since $\zeta^{p^a} = 1$ and $\zeta^{p^{a-1}} \neq 1$, $\zeta$ is a root of $\Phi$. We show that $\Phi$ is irreducible by Eisenstein's criterion applied to $\Phi(x + 1)$, which is enough by @prop:irrt-shift. Modulo $p$, $(x - 1)^{p^b} \equiv x^{p^b} - 1$ for every $b$, since the middle binomial coefficients of a $p$-th power are divisible by $p$. So modulo $p$,
$$ \Phi(x) \equiv \frac{(x - 1)^{p^a}}{(x - 1)^{p^{a-1}}} = (x - 1)^{p^{a-1}(p-1)}, \qquad \Phi(x + 1) \equiv x^{p^{a-1}(p-1)} . $$
So every coefficient of $\Phi(x + 1)$ but the leading one is divisible by $p$. The constant term is $\Phi(1) = p$, since $y = 1$ at $x = 1$, and $p^2$ does not divide it. By @thm:irrt-eisenstein, $\Phi(x + 1)$ is irreducible, and so is $\Phi$. So $\Phi$ is the minimal polynomial of $\zeta$.
:::

::: lean lem:rcc-prime-power
:::

For $a = 1$ this is the irreducibility of $1 + x + \dots + x^{p-1}$ from A4 (@prop:irrt-cyclotomic-prime). The primes that the regular polygons allow have a special form.

::: definition def:rcc-fermat-prime (Fermat prime)
A **Fermat prime** is a prime number of the form $2^{2^k} + 1$ with $k \geq 0$.
:::

::: lean def:rcc-fermat-prime
:::

For $k = 0, 1, 2, 3, 4$ the numbers $2^{2^k} + 1$ are 3, 5, 17, 257 and 65537, all prime. Fermat guessed that all such numbers are prime. Euler found that $2^{32} + 1 = 641 \cdot 6700417$. No other Fermat prime is known.

::: theorem thm:rcc-polygon-necessary (Which regular polygons can be constructed: the necessary condition) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
If the regular $n$-gon is constructible, then
$$ n = 2^k p_1 p_2 \cdots p_r $$
with $k \geq 0$ and $p_1, \dots, p_r$ distinct Fermat primes.
:::

::: proof
Let $\zeta_n$ be constructible, and let $p^a$ be a prime power that divides $n$. Then $\zeta_n^{n/p^a} = e^{2\pi i/p^a}$ is constructible, so by @lem:rcc-prime-power and @thm:rcc-wantzel, $p^{a-1}(p - 1)$ is a power of 2. For an odd prime $p$ this forces $a = 1$ and $p - 1 = 2^m$. So each odd prime divides $n$ at most once, and has the form $2^m + 1$.

It remains to show that $m$ is a power of 2. Suppose $m = st$ with $t > 1$ odd. Since $u + 1$ divides $u^t + 1$ for odd $t$, the number $2^s + 1$ divides $2^{st} + 1$, and $1 < 2^s + 1 < 2^m + 1$. Then $2^m + 1$ is not prime. So $m$ has no odd factor $t > 1$, and $m$ is a power of 2.
:::

Gauss proved the converse in his Disquisitiones of 1801 [@gauss1801]: the $n$-gon is constructible for every such $n$. The pentagon is the case $p = 5$, and @ex:rcc-gauss-17 is the case $p = 17$. Chapter 7 proves the converse with the Galois group of $\mathbb{Q}(\zeta_n)$. @exr:rcc-phi-power-two shows that the condition on $n$ says that $\varphi(n)$ is a power of 2, where $\varphi$ is Euler's phi function. @fig:rcc-polygons marks the $n \leq 100$ that pass.

::: figure fig:rcc-polygons {fig=a5-rcc-polygons width=0.95}
The $n$ from 3 to 100 for which the regular $n$-gon is constructible, as shaded squares in a grid of ten rows of ten. There are 24 of them: 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 24, 30, 32, 34, 40, 48, 51, 60, 64, 68, 80, 85 and 96.
:::

The test is quick to run on a computer.

::: algorithm alg:rcc-polygon-test (The test of Gauss for the regular n-gon)
1. divide $n$ by 2 as long as it is even
2. for each odd prime $p$ dividing what is left
3. | fail if $p^2$ divides it or $p - 1$ is not a power of 2
4. pass
:::

```go file=examples/A5/construct/construct.go region=polygon
// Constructible reports whether the regular n-gon passes the test of
// Gauss: n is a power of 2 times a product of distinct Fermat primes.
func Constructible(n int) bool {
    if n < 3 {
        return false
    }
    for n%2 == 0 {
        n /= 2
    }
    for p := 3; n > 1; p += 2 {
        if n%p != 0 {
            continue
        }
        n /= p
        if n%p == 0 || !FermatPrime(p) {
            return false
        }
    }
    return true
}

```

The test `TestPhiAgrees` checks that it agrees with "$\varphi(n)$ is a power of 2" for every $n \leq 300$; 37 of these $n$ pass.

::: check chk:rcc-polygons
1. Which of the regular 12-gon, 14-gon, 20-gon and 51-gon are constructible?
2. Use @lem:rcc-prime-power to find the degree of $e^{2\pi i/9}$ and of $e^{2\pi i/25}$.
3. Show that $2^2 + 1$ divides $2^6 + 1$ and that $2^4 + 1$ divides $2^{12} + 1$. Why are 65 and 4097 not Fermat primes?
:::
