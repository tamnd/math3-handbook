---
title: Finding units
---

How do we find units, and how do we know that they are fundamental? These are two different problems. A search solves the first, and a lower bound for units solves the second.

## Units from two equal ideals

The proof of @lem:unth-one-large contains a method that works by hand. Collect elements of small norm, factor the ideals that they generate, and look for two products of these elements that generate the same ideal. Their quotient is a unit.

::: example ex:unth-cube-root-5 (A unit of $\mathbb{Q}(\sqrt[3]5)$)
Let $\theta = \sqrt[3]5 = 1.709\ldots$. For rational $x, y, z$ the norm in $\mathbb{Q}(\sqrt[3]m)$ is
$$ \operatorname{N}(x + y\theta + z\theta^2) = x^3 + my^3 + m^2z^3 - 3mxyz . $$ {#eq:unth-pure-norm}
So $\operatorname{N}(\theta - 1) = 4$ and $\operatorname{N}(3 - \theta^2) = 27 - 25 = 2$. By Chapter 2 the ring $\mathcal{O}_K$ is $\mathbb{Z}[\theta]$ (@prop:nrmd-pure-cubic). Modulo $2$ we have $x^3 - 5 = (x - 1)(x^2 + x + 1)$, so there are two primes over $2$: $\mathfrak{p}$ of norm $2$ with $\theta \equiv 1$, and $\mathfrak{q}$ of norm $4$ (@thm:ramk-kummer-dedekind). The ideal $(3 - \theta^2)$ of norm $2$ is $\mathfrak{p}$. The ideal $(\theta - 1)$ of norm $4$ is $\mathfrak{p}^2$ or $\mathfrak{q}$, and $\theta - 1 \in \mathfrak{p}$, so it is $\mathfrak{p}^2$. Hence
$$ \varepsilon = \frac{\theta - 1}{(3 - \theta^2)^2} = 41 + 24\theta + 14\theta^2 = 122.975\ldots $$
is a unit.
:::

Two elements of norm $4$ and $2$ gave a unit with much larger coefficients. This is typical: units can be large when the elements of small norm are small.

Is $\varepsilon$ fundamental? Let $\varepsilon_1 > 1$ be the fundamental unit. Then $\varepsilon = \varepsilon_1^k$ with $k \geq 1$. If we know a number $A$ with $\varepsilon_1 > A$, then $A^k < \varepsilon$, and only finitely many $k$ are left to test.

## A lower bound for a cubic unit

Let $K$ be a cubic field with one real embedding. We see $K$ as a subfield of $\mathbb{R}$. The signature is $(1, 1)$, so $r = 1$ and $d_K < 0$. If a unit $u > 1$ is small, then its conjugates are small too, and the discriminant of $\mathbb{Z}[u]$ is small. But this discriminant is a multiple of $d_K$.

::: lemma lem:unth-artin (Artin's bound) {lean="none: the bound of Artin on the discriminant through a unit is a long real estimate that Mathlib does not have"}
Let $K \subset \mathbb{R}$ be a cubic field with $d_K < 0$, and let $u > 1$ be a unit of $K$. Then
$$ \lvert d_K\rvert < 4u^3 + 24 . $$
:::

For the proof write the other two conjugates of $u$ as $x^{-1}e^{\pm i\varphi}$ with $x = \sqrt u$. The discriminant of $\mathbb{Z}[u]$ is then a function of $x$ and $\varphi$, and a maximum over $\varphi$ gives the bound. @exr:unth-artin asks for the steps. We put
$$ A_K = \Bigl( \frac{\lvert d_K\rvert - 24}4 \Bigr)^{1/3} $$ {#eq:unth-artin-bound}
for $\lvert d_K\rvert > 24$. The lemma says that every unit $u > 1$ is larger than $A_K$. If $u$ is a power $\varepsilon_1^k$ of the fundamental unit with $k \geq 2$, then
$$ u > A_K^k \geq A_K^2, \qquad \varepsilon_1 = u^{1/k} \leq \sqrt u . $$ {#eq:unth-artin-power}
The step to $A_K^2$ needs $A_K \geq 1$, that is $\lvert d_K\rvert \geq 28$. So a unit $u$ with $1 < u \leq A_K^2$ is fundamental.

::: example ex:unth-pure-cubics (Three pure cubic fields)
1. Let $K = \mathbb{Q}(\sqrt[3]2)$. Here $d_K = -108$ (@ex:nrmd-cube-root-10), so $A_K = 21^{1/3} = 2.758\ldots$ and $A_K^2 = 7.61\ldots$. The unit $1 + \sqrt[3]2 + \sqrt[3]4 = 3.847\ldots$ is smaller than $A_K^2$. So it is the fundamental unit, and $R_K = \log 3.847\ldots = 1.347\ldots$.
2. Let $K = \mathbb{Q}(\sqrt[3]7)$. By @prop:nrmd-pure-cubic $d_K = -27 \cdot 49 = -1323$, because $7 \not\equiv \pm1 \pmod 9$. So $A_K = (1299/4)^{1/3} = 6.87\ldots$ and $A_K^2 = 47.24\ldots$. The unit $4 + 2\sqrt[3]7 + \sqrt[3]{49} = 11.485\ldots$ is the inverse of $2 - \sqrt[3]7$, and it is smaller than $A_K^2$. So it is the fundamental unit, and $R_K = 2.441\ldots$.
3. Let $K = \mathbb{Q}(\sqrt[3]5)$, with $d_K = -675$ and $A_K = 5.45\ldots$. For $\varepsilon = 122.97\ldots$ of @ex:unth-cube-root-5 the bound leaves work: $A_K^2 < \varepsilon < A_K^3 = 162.75$. So $\varepsilon$ is $\varepsilon_1$ or $\varepsilon_1^2$ for the fundamental unit $\varepsilon_1$. Modulo $11$ the number $\theta$ can be $3$, because $3^3 = 27 \equiv 5$. So there is a ring homomorphism $\mathbb{Z}[\theta] \to \mathbb{Z}/11\mathbb{Z}$ with $\theta \mapsto 3$. It sends $\varepsilon$ to $41 + 72 + 126 \equiv 8$. The squares modulo $11$ are $0, 1, 3, 4, 5, 9$, so $\varepsilon$ is not a square. Hence $\varepsilon$ is fundamental, and $R_K = 4.811\ldots$.
:::

@fig:unth-cubic shows the units of the first field at both embeddings.

::: figure fig:unth-cubic {fig=t2-unth-cubic width=0.85}
The powers $\varepsilon^k$ of the fundamental unit of $\mathbb{Q}(\sqrt[3]2)$. On the left $\log\varepsilon^k$ at the real embedding. On the right the points $\sigma_2(\varepsilon^k)$ in the complex plane for $k = -2, \dots, 2$. The point nearest to $0$ belongs to $k = 2$. They turn around $0$ and move away from it when $\varepsilon^k$ gets smaller, since $\lvert\sigma_2(\varepsilon^k)\rvert^2 = \varepsilon^{-k}$.
:::

The bound says nothing for $\lvert d_K\rvert \leq 24$. There is one such case that we use: the root $a = 1.324\ldots$ of $x^3 - x - 1$ is a unit in the field with $d_K = -23$. @exr:unth-minus-23 shows that $a$ is fundamental. So $R_K = \log a = 0.281\ldots$ there.

## A search

For the fields $\mathbb{Q}(\sqrt[3]m)$ we now have a complete method. Let $\theta = \sqrt[3]m$, and write an element of $\mathcal{O}_K$ in the integral basis $1, \theta, \omega$ of @prop:nrmd-pure-cubic as $\alpha = x + y\theta + c\omega$. For a unit $u > 1$ the complex conjugates have the absolute value $u^{-1/2} < 1$. This leaves only a few pairs $(x, y)$ for each $c$. The trace of $\alpha\theta$ is $Tc$ with a positive integer $T$, because $1 \cdot \theta$ and $\theta \cdot \theta$ have trace $0$. For a unit $u > 1$ it differs from the real number $u\theta$ by less than $2\theta$. So
$$ \frac{\theta(u - 2)}T < c < \frac{\theta(u + 2)}T . $$ {#eq:unth-column}
The search goes through $c = 1, 2, 3, \dots$ and stops at the first unit $u > 1$ that it finds. Artin's bound proves that this unit is fundamental. First, $\lvert d_K\rvert \geq 108$ for all these fields. Indeed $\lvert d_K\rvert$ is $27h^2k^2$ or $3h^2k^2$ with $m = hk^2$. For $hk \leq 5$ the number $m$ is $2, 3, 4, 5, 9$ or $25$, and none of these is $\pm1$ modulo $9$. So the fundamental unit is $\varepsilon_1 > 21^{1/3} > 2.7$, and its coefficient $c$ is positive. If $u = \varepsilon_1^k$ with $k \geq 2$, then $u > 7$ and $\varepsilon_1 \leq \sqrt u$. For $u > 7$ we have $\sqrt u + 2 < u - 2$. By @eq:unth-column the coefficient of $\varepsilon_1$ is then smaller than that of $u$, so the search would have stopped at $\varepsilon_1$.

::: algorithm alg:unth-cubic (The fundamental unit of a pure cubic field) {lean="none: the algorithm certifies the unit by the bound of Artin, which Mathlib does not have"}
Input: a cube-free integer $m \geq 2$. Output: the fundamental unit $\varepsilon_1 > 1$ of $\mathbb{Q}(\sqrt[3]m)$. The program uses floating point numbers to choose candidates, and checks each norm with integers.

```go file=examples/T2/units/units.go region=cubic
// Fundamental returns the fundamental unit of the field of t, the cube root
// of the cube-free number m > 1. The third basis element is
// (p + q*t + t^2/k)/s.
func Fundamental(m int64) Elem {
    _, k := split(m)
    p, q, s := int64(0), int64(0), int64(1)
    if m%9 == 1 {
        p, q, s = k, k, 3
    } else if m%9 == 8 {
        p, q, s = k, -k, 3
    }
    t, d := math.Cbrt(float64(m)), k*s
    for c := int64(1); ; c++ {
        // The conjugate is X + Y*t*w + Z*t^2*w^2 with a cube root of unity w.
        z := float64(c) / float64(d)
        y0 := z*t - float64(c*q)/float64(s) // near this y the imaginary part is 0
        for y := math.Ceil(y0 - 1.2/t); y <= y0+1.2/t; y++ {
            Y := y + float64(c*q)/float64(s)
            x0 := (Y*t+z*t*t)/2 - float64(c*p)/float64(s)
            for x := math.Ceil(x0 - 1); x <= x0+1; x++ {
                X := x + float64(c*p)/float64(s)
                re, im := X-(Y*t+z*t*t)/2, (Y-z*t)*t*math.Sqrt(3)/2
                u := X + Y*t + z*t*t
                if u <= 1 || (re*re+im*im)*u > 4 { // the exact value is 1
                    continue
                }
                e := Elem{int64(x)*d + c*k*p, int64(y)*d + c*k*q, c, d}
                if e.IsUnit(m) {
                    return e
                }
            }
        }
    }
}
```
:::

The search ends, because units exist by @thm:unth-dirichlet. It can be slow, since the number of steps grows with $\varepsilon_1$ and not with its number of digits. For $m = 23$ it would take $267901370$ steps, and for $m = 29$ about $10^{16}$ (@exr:unth-pure-table). Methods for large fields combine many relations between ideals, as in our example with $\sqrt[3]5$. They find the class group and the units together [@cohen1993].

::: check chk:unth-finding
1. In $\mathbb{Z}[\sqrt{10}]$ compute the norms of $4 + \sqrt{10}$ and $2 + \sqrt{10}$. Can you make a unit from them?
2. Show that $\sqrt[3]9 - 2$ gives the fundamental unit of $\mathbb{Q}(\sqrt[3]3)$. Here $d_K = -243$.
3. Let $K$ be a cubic field with $d_K = -200$ and let $u = 13.5$, rounded, be a unit. Which powers $u = \varepsilon_1^k$ are possible after @lem:unth-artin?
:::
