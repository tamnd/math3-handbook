---
title: The Minkowski bound
---

## A small element in each ideal

For a number field $K$ of degree $n$ and signature $(r_1, r_2)$ let
$$ M_K = \Bigl( \frac4\pi \Bigr)^{r_2}\frac{n!}{n^n}\sqrt{\lvert d_K \rvert} . $$ {#eq:geon-mk}
This number is the **Minkowski bound** of $K$. It depends only on $n$, $r_2$ and $d_K$.

::: theorem thm:geon-small-element (A small element in each ideal)
Every nonzero ideal $\mathfrak{a}$ of $\mathcal{O}_K$ contains an element $\alpha \neq 0$ with
$$ \lvert\operatorname{N}(\alpha)\rvert \leq M_K \operatorname{N}\mathfrak{a} . $$
:::

::: proof
Choose $t > 0$ such that the body $B_{r_1,r_2}(t)$ of @eq:geon-body has exactly the volume $2^n\operatorname{covol}(j_K(\mathfrak{a}))$. By @lem:geon-volume and @thm:geon-covolume this means
$$ 2^{r_1}\Bigl( \frac\pi2 \Bigr)^{r_2}\frac{t^n}{n!} = 2^{n-r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
Since $n - r_1 = 2r_2$, the powers of $2$ combine to $4^{r_2}$, and
$$ t^n = n!\,\Bigl( \frac4\pi \Bigr)^{r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
The body is compact, convex and symmetric. By @cor:geon-compact it contains $j_K(\alpha)$ for some $\alpha \neq 0$ in $\mathfrak{a}$. By @eq:geon-norm and part 2 of @lem:geon-volume, $\lvert\operatorname{N}(\alpha)\rvert \leq (t/n)^n = t^n/n^n$, and this is $M_K\operatorname{N}\mathfrak{a}$.
:::

::: lean thm:geon-small-element
:::

The quotient $\lvert\operatorname{N}(\alpha)\rvert/\operatorname{N}\mathfrak{a}$ is a positive integer. So the theorem says that this integer can be made at most $\lfloor M_K \rfloor$, for all ideals of $K$ with one bound. This is what Chapter 6 needs for the class group.

::: algorithm alg:geon-bound (The Minkowski bound)
Input: the degree $n$, the number $r_2$ and the discriminant $d_K$. Output: $M_K$ as a floating point number.

```go file=examples/T2/lattice/lattice.go region=bound
// Bound returns the constant M_K of a number field of degree n with r2 pairs
// of complex embeddings and the discriminant d.
func Bound(n, r2 int, d int64) float64 {
    m := math.Sqrt(math.Abs(float64(d)))
    for i := 1; i <= n; i++ {
        m *= float64(i) / float64(n) // together n!/n^n
    }
    for range r2 {
        m *= 4 / math.Pi
    }
    return m
}
```
:::

::: lean alg:geon-bound
:::

| $K$ | $n$ | $r_2$ | $d_K$ | $M_K$ |
| --- | --- | --- | --- | --- |
| $\mathbb{Q}(\sqrt{-5})$ | $2$ | $1$ | $-20$ | $2.847$ |
| $\mathbb{Q}(\sqrt{-23})$ | $2$ | $1$ | $-23$ | $3.053$ |
| $\mathbb{Q}(\sqrt{10})$ | $2$ | $0$ | $40$ | $3.162$ |
| $\mathbb{Q}(\sqrt[3]2)$ | $3$ | $1$ | $-108$ | $2.940$ |

For $\mathbb{Q}(\sqrt{-5})$ this is the bound @eq:geon-opening-bound from the discs. For quadratic fields $M_K$ is $\frac2\pi\sqrt{\lvert d_K \rvert}$ or $\frac12\sqrt{d_K}$ (@fig:geon-bound). A real field has the better constant.

::: figure fig:geon-bound {fig=t2-geon-bound width=0.85}
The Minkowski bound of the quadratic fields with $\lvert d_K \rvert \leq 200$, one dot for each field. The upper curve is $\frac2\pi\sqrt{\lvert d \rvert}$ for imaginary fields, and the lower curve is $\frac12\sqrt d$ for real fields. Below the line $M_K = 2$ every nonzero ideal contains an element with $\lvert\operatorname{N}(\alpha)\rvert = \operatorname{N}\mathfrak{a}$, so every ideal is principal.
:::

::: example ex:geon-two-ideals (Two ideals)
1. Let $K = \mathbb{Q}(\sqrt{-23})$ and $\omega = \frac12(1 + \sqrt{-23})$, so $\operatorname{N}(x + y\omega) = x^2 + xy + 6y^2$. By the theorem each ideal contains $\alpha$ with $\operatorname{N}(\alpha) = k\operatorname{N}\mathfrak{a}$ and $1 \leq k \leq 3$. The ideal $(2, \omega)$ has norm $2$. No element has norm $2$, because $y \neq 0$ gives a norm of at least $\frac{23}{4}$. So $k = 1$ is impossible, and the element $2$ of norm $4$ gives $k = 2$.
2. Let $K = \mathbb{Q}(\sqrt{10})$. The ideal $\mathfrak{a} = (3, 1 + \sqrt{10})$ has norm $3$, and again $\lvert\operatorname{N}(\alpha)\rvert = k\operatorname{N}\mathfrak{a}$ with $k \leq 3$ for some $\alpha$. The equation $a^2 - 10b^2 = \pm3$ has no solution, because $\pm3$ is not a square modulo $10$. The element $4 + \sqrt{10} = 3 + (1 + \sqrt{10})$ of $\mathfrak{a}$ has norm $6$, so $k = 2$ is possible and is the smallest value. This element is $7.16\ldots$ and its conjugate is $0.83\ldots$. So it is not near $0$ in the plane, but its norm is small.
:::

## The shortest element, in the imaginary quadratic case

The theorem says that $\alpha$ exists. In an imaginary quadratic field a method that is almost Euclid's algorithm finds the best one. The norm is $\lvert\alpha\rvert^2$, so we look for a shortest vector of a plane lattice. For vectors $v, w$ in the plane, $\operatorname{Re}(v\bar w)$ is their inner product.

::: lemma lem:geon-reduced (A reduced basis of a plane lattice)
Let $v, w$ be a basis of a lattice $\Lambda$ in $\mathbb{C} = \mathbb{R}^2$ with $\lvert v \rvert \leq \lvert w \rvert$ and $2\lvert\operatorname{Re}(v\bar w)\rvert \leq \lvert v \rvert^2$. Then no nonzero vector of $\Lambda$ is shorter than $v$.
:::

::: proof
Let $a, b$ be integers, not both $0$. Then
$$ \lvert av + bw \rvert^2 = a^2\lvert v \rvert^2 + 2ab\operatorname{Re}(v\bar w) + b^2\lvert w \rvert^2 \geq (a^2 - \lvert ab \rvert + b^2)\lvert v \rvert^2 , $$
and $a^2 - \lvert ab \rvert + b^2$ is a positive integer, since it is at least $\frac12(a^2 + b^2) > 0$.
:::

::: lean lem:geon-reduced
:::

::: algorithm alg:geon-short (A shortest element of an ideal) {lean="none: the input is the Hermite normal form of an ideal, which Mathlib does not have"}
Input: a nonzero ideal $\mathfrak{a}$ of the ring of integers of an imaginary quadratic field, in Hermite normal form. Output: a reduced basis $v, w$ of $\mathfrak{a}$, so $v$ is an element of smallest norm.

```go file=examples/T2/lattice/lattice.go region=short
// Short returns a reduced basis v, w of the ideal a in the ring Z[w] of an
// imaginary quadratic field. The first vector v is a shortest nonzero element
// of a, so N(v) is the smallest norm.
func Short(r ideals.Ring, a ideals.Ideal) (v, w ideals.Elem) {
    v = ideals.Elem{a[0][0], a[0][1]}
    w = ideals.Elem{a[1][0], a[1][1]}
    for {
        if Pairing(r, w, w) < Pairing(r, v, v) {
            v, w = w, v
        }
        q := nearest(Pairing(r, v, w), Pairing(r, v, v))
        if q == 0 {
            return v, w
        }
        w = ideals.Elem{w[0] - q*v[0], w[1] - q*v[1]}
    }
}
```
:::

Each step replaces $w$ by $w - qv$, where $q$ is an integer nearest to $\operatorname{Re}(v\bar w)/\lvert v \rvert^2$. So $v, w$ stays a basis. When $q = 0$, both conditions of the lemma hold. The program ends, because $\operatorname{N}(v) + \operatorname{N}(w)$ is a positive integer that becomes smaller in each step, with one exception. If the quotient is exactly $\frac12$, then $\operatorname{N}(w)$ stays the same, the next quotient is $-\frac12$, and the program stops there.

::: example ex:geon-short (An ideal of norm $103$)
Let $\omega = \sqrt{-5}$ and $\mathfrak{a} = (103, 43 + \omega)$, with $43^2 + 5 = 18 \cdot 103$. The longer of the two basis elements is $103$. Subtract twice $43 + \omega$, which leaves $17 - 2\omega$ of norm $309$. Subtract this twice from $43 + \omega$, which leaves $9 + 5\omega$ of norm $206$. Then $v = 9 + 5\omega$ and $17 - 2\omega$ have the inner product $153 - 50 = 103 = \frac12\operatorname{N}(v)$, so the basis is reduced. The smallest norm in $\mathfrak{a}$ is $206 = 2 \cdot 103$, and $\mathfrak{a}$ is not principal.
:::

The tests of the package compare the program with a search. They check @thm:geon-small-element for all ideals of norm at most $200$ in the fields $\mathbb{Q}(\sqrt d)$ with $d = -1, -5, -23, -26, -163$.

## Every other field has a ramified prime

The theorem for $\mathfrak{a} = \mathcal{O}_K$ has a consequence for the discriminant.

::: theorem thm:geon-ramified-prime (The discriminant is not $\pm1$)
Let $K$ be a number field of degree $n$. Then
$$ \lvert d_K \rvert \geq \Bigl( \frac\pi4 \Bigr)^{2r_2}\Bigl( \frac{n^n}{n!} \Bigr)^2 \geq \frac{\pi^n}{4} . $$ {#eq:geon-lower}
If $K \neq \mathbb{Q}$, then $\lvert d_K \rvert > 1$, and at least one prime is ramified in $K$.
:::

::: proof
The ideal $\mathcal{O}_K$ contains $\alpha \neq 0$ with $1 \leq \lvert\operatorname{N}(\alpha)\rvert \leq M_K$. So $M_K \geq 1$, and this is the first inequality. Since $2r_2 \leq n$ and $\frac\pi4 < 1$, the middle term is at least
$$ a_n = \Bigl( \frac\pi4 \Bigr)^n\Bigl( \frac{n^n}{n!} \Bigr)^2 . $$
Here $a_1 = \frac\pi4$, and
$$ \frac{a_{n+1}}{a_n} = \frac\pi4\Bigl( 1 + \frac1n \Bigr)^{2n} \geq \frac\pi4 \cdot 2^2 = \pi , $$
because $(1 + \frac1n)^n \geq 1 + n \cdot \frac1n = 2$. So $a_n \geq \frac\pi4\pi^{n-1} = \frac{\pi^n}{4}$.

For $n \geq 2$ this is at least $\frac{\pi^2}{4} = 2.46\ldots > 1$. So $d_K \neq \pm1$, and some prime $p$ divides $d_K$. By @thm:ramk-discriminant it is ramified in $K$.
:::

::: lean thm:geon-ramified-prime
:::

So $\mathbb{Q}$ has no unramified extension except itself. The reason is geometric. If $\lvert d_K \rvert$ were $1$ for some $n \geq 2$, then the lattice $j_K(\mathcal{O}_K)$ would have so small a covolume that an integer of $K$ other than $0$ had a norm between $-1$ and $1$.

::: check chk:geon-bound
1. Compute $M_K$ for $K = \mathbb{Q}(i)$, $\mathbb{Q}(\sqrt2)$ and $\mathbb{Q}(\sqrt{-7})$. What follows for the ideals of these fields?
2. The ideal $(2, 1 + \sqrt{-5})$ has norm $2$. Apply @alg:geon-short to it by hand.
3. Show that a cubic field has $\lvert d_K \rvert \geq 13$, and a cubic field with three real embeddings has $d_K \geq 21$.
:::
