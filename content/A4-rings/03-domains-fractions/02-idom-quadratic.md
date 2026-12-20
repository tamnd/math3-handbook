---
title: Quadratic integer rings
---

The Gaussian integers $\mathbb{Z}[i]$ of Chapter 1 add a square root of $-1$ to the integers. In the same way we can add a square root of any integer that is not a square. These rings are the first test cases for factorization, and Chapter 4 uses them often.

## The rings Z[√d]

::: definition def:idom-quadratic-ring (Quadratic integer ring)
Let $d$ be an integer that is not a square, so that $d \neq 0, 1$. Put $\sqrt d = i\sqrt{\lvert d \rvert}$ when $d < 0$. The **quadratic integer ring** $\mathbb{Z}[\sqrt d]$ is the set of the complex numbers $a + b\sqrt d$ with integers $a$ and $b$.
:::

::: lean def:idom-quadratic-ring
:::

The set $\mathbb{Z}[\sqrt d]$ contains $1$ and is closed under differences. It is closed under products, since $(\sqrt d)^2 = d$ gives
$$ (a + b\sqrt d)(c + e\sqrt d) = (ac + dbe) + (ae + bc)\sqrt d . $$ {#eq:idom-product}
So it is a subring of $\mathbb{C}$ by @prop:rng-subring-test, and it is a domain, as a subring of a field. For $d = -1$ it is $\mathbb{Z}[i]$. For $d > 0$ it lies in $\mathbb{R}$.

Each element has only one form $a + b\sqrt d$. Indeed, let $a + b\sqrt d = a' + b'\sqrt d$ with $b \neq b'$. Then $\sqrt d = (a - a')/(b' - b)$ is a rational number. This is false: for $d < 0$, $\sqrt d$ is not real, and for $d > 0$, $\sqrt d$ is irrational by @exr:pc-sqrt-irrational. So $b = b'$, and then $a = a'$.

::: definition def:idom-norm (Norm)
The conjugate of $x = a + b\sqrt d$ in $\mathbb{Z}[\sqrt d]$ is $\bar x = a - b\sqrt d$. The **norm** of $x$ is the integer
$$ N(x) = x \bar x = a^2 - db^2 . $$
:::

::: lean def:idom-norm
:::

For $d < 0$ the conjugate is the complex conjugate, and $N(x) = \lvert x \rvert^2 = a^2 + \lvert d \rvert b^2$ is the squared distance of $x$ from $0$. This is the squared radius in @fig:idom-opening. For $d > 0$ the conjugate is not the complex conjugate, and the norm can be negative: $N(1 + \sqrt 2) = 1 - 2 = -1$. In both cases $N(x) = 0$ only for $x = 0$, since $a^2 = db^2$ with $b \neq 0$ would make $d = (a/b)^2$ a square.

::: proposition prop:idom-norm-multiplicative (The norm is multiplicative)
For all $x$ and $y$ in $\mathbb{Z}[\sqrt d]$, $\overline{xy} = \bar x \bar y$ and $N(xy) = N(x)N(y)$.
:::

::: proof
Let $x = a + b\sqrt d$ and $y = c + e\sqrt d$. By @eq:idom-product with $-b$ and $-e$ in place of $b$ and $e$, $\bar x \bar y = (ac + dbe) - (ae + bc)\sqrt d$, and this is $\overline{xy}$. So $N(xy) = xy \, \overline{xy} = x \bar x \, y \bar y = N(x)N(y)$, since the ring is commutative.
:::

::: lean prop:idom-norm-multiplicative
:::

Written out, the proposition is the identity
$$ (a^2 - db^2)(c^2 - de^2) = (ac + dbe)^2 - d(ae + bc)^2 , $$
which Brahmagupta knew in the seventh century. @exr:idom-norm-mult uses it to write numbers as sums of two squares.

## Units

The norm turns questions about $\mathbb{Z}[\sqrt d]$ into questions about integers. The first one is which elements are units.

::: proposition prop:idom-units-norm (Units have norm ±1)
An element $x$ of $\mathbb{Z}[\sqrt d]$ is a unit exactly when $N(x) = \pm 1$. Then $x^{-1} = N(x)\bar x$.
:::

::: proof
Let $xy = 1$. Then $N(x)N(y) = N(1) = 1$ by @prop:idom-norm-multiplicative. Both factors are integers, so $N(x) = \pm 1$. Conversely, let $N(x) = \pm 1$. Then $x \cdot N(x)\bar x = N(x)^2 = 1$, and $N(x)\bar x$ lies in $\mathbb{Z}[\sqrt d]$.
:::

::: lean prop:idom-units-norm
:::

::: example ex:idom-units-imaginary (Units for d < 0)
Let $d < 0$. A unit $a + b\sqrt d$ has $a^2 + \lvert d \rvert b^2 = 1$. For $d = -1$ this gives the four units $\pm 1$ and $\pm i$, as in @exr:rng-gaussian-units. For $d \leq -2$ it forces $b = 0$ and $a = \pm 1$. So $\mathbb{Z}[\sqrt{-5}]^{\times} = \{1, -1\}$.
:::

For $d < 0$ the elements of a given norm lie on a circle, so there are only finitely many. @fig:idom-norms shows the norms of the Gaussian integers in a box. The norm $2$ of $1 + i$ times the norm $5$ of $2 + i$ is the norm $10$ of their product $(1 + i)(2 + i) = 1 + 3i$. The numbers $3$, $7$, $11$ and $12$ never occur as norms. They are not sums of two squares.

::: figure fig:idom-norms {fig=a4-idom-norms width=0.6}
The norm $a^2 + b^2$ of each Gaussian integer $a + bi$ with $\lvert a \rvert, \lvert b \rvert \leq 4$, with a darker shade for a larger norm. The ringed cells are $1 + i$, $2 + i$ and their product $1 + 3i$, with the norms $2$, $5$ and $10 = 2 \cdot 5$.
:::

For $d > 0$ the picture changes. The elements of norm $\pm 1$ lie on the two hyperbolas $a^2 - db^2 = \pm 1$, and there can be infinitely many units.

::: example ex:idom-sqrt2-powers (The powers of 1 + √2)
Let $\varepsilon = 1 + \sqrt 2$ in $\mathbb{Z}[\sqrt 2]$. Then $N(\varepsilon) = -1$, so $\varepsilon$ is a unit with $\varepsilon^{-1} = -\bar\varepsilon = -1 + \sqrt 2$. Its powers are
$$ \varepsilon^2 = 3 + 2\sqrt 2, \qquad \varepsilon^3 = 7 + 5\sqrt 2, \qquad \varepsilon^4 = 17 + 12\sqrt 2 , $$
with norms $1, -1, 1$. Since $\varepsilon > 1$, the powers $\varepsilon^n$ are all different, so $\mathbb{Z}[\sqrt 2]$ has infinitely many units.
:::

Multiplication by $\varepsilon$ sends $a + b\sqrt 2$ to $(a + 2b) + (a + b)\sqrt 2$. So it moves the units along the two hyperbolas of @fig:idom-units-sqrt2, from one hyperbola to the other at each step.

::: figure fig:idom-units-sqrt2 {fig=a4-idom-units-sqrt2 width=0.85}
The units $a + b\sqrt 2$ of $\mathbb{Z}[\sqrt 2]$ as the points $(a, b)$. The solid hyperbola is $a^2 - 2b^2 = 1$ and the dashed one is $a^2 - 2b^2 = -1$. The arrows follow $1$, $\varepsilon$, $\varepsilon^2$ and $\varepsilon^3$ for $\varepsilon = 1 + \sqrt 2$. They change hyperbola at each step and move out along the asymptotes $b = \pm a/\sqrt 2$.
:::

::: proposition prop:idom-sqrt2-units (The units of Z[√2])
The units of $\mathbb{Z}[\sqrt 2]$ are the numbers $\pm(1 + \sqrt 2)^n$ with $n \in \mathbb{Z}$.
:::

::: proof
Put $\varepsilon = 1 + \sqrt 2$. First let $v = a + b\sqrt 2$ be a unit with $v > 1$. We show that $v \geq \varepsilon$. We have $v\bar v = \pm 1$, so $\lvert \bar v \rvert = 1/v < 1$. Then $2a = v + \bar v > 1 - 1 = 0$ and $2b\sqrt 2 = v - \bar v > 1 - 1 = 0$. So $a$ and $b$ are positive integers, and $v = a + b\sqrt 2 \geq 1 + \sqrt 2 = \varepsilon$.

Now let $u$ be any unit. Replace $u$ by $-u$ if needed, so that $u > 0$. Since $\varepsilon > 1$, there is an integer $n$ with $\varepsilon^n \leq u < \varepsilon^{n+1}$. The unit $v = u\varepsilon^{-n}$ satisfies $1 \leq v < \varepsilon$. By the first part, $v$ is not greater than $1$, so $v = 1$ and $u = \varepsilon^n$.
:::

::: lean prop:idom-sqrt2-units
:::

The same argument works for every $d > 1$, once one unit other than $\pm 1$ is known. It then gives a least unit $\varepsilon > 1$, and all units are $\pm \varepsilon^n$. @exr:idom-sqrt3-units does this for $d = 3$, and @exr:idom-pell for every $d$.

## Factoring with the norm

An element of a domain that is not $0$ and not a unit can sometimes be written as a product of two non-units. In $\mathbb{Z}[\sqrt d]$ with $d < 0$, the norm finds all such products. If $x = yz$ with non-units $y$ and $z$, then $N(y)N(z) = N(x)$ with $N(y) > 1$ and $N(z) > 1$. So $N(y)$ is a divisor $m$ of $N(x)$ with $1 < m < N(x)$. There are finitely many elements of norm $m$, and we test each one.

To test whether $y$ divides $x$, compute in $\mathbb{C}$: $x/y = x\bar y/N(y)$. So $y$ divides $x$ in $\mathbb{Z}[\sqrt d]$ exactly when the integer $N(y)$ divides both coefficients of $x\bar y$. Each factorization appears twice, as $yz$ and as $zy$, and once more for each unit $u$, as $(uy)(u^{-1}z)$. We list each one once.

::: algorithm alg:idom-factor-norm (The factorizations of x by the norm, for d < 0)
1. $n \gets N(x)$
2. for each $m = 2, 3, \dots$ with $m^2 \leq n$ and $m \mid n$
3. | for each $y = a + b\sqrt d$ with $a^2 + \lvert d \rvert b^2 = m$
4. | | if $m$ divides both coefficients of $x\bar y$
5. | | | $z \gets x\bar y/m$
6. | | | record the pair $\{y, z\}$, unless it is already recorded up to order and units
7. return the recorded pairs
:::

The bound $m^2 \leq n$ in step 2 is enough, since one of the two factors has the smaller norm. The norm $m$ is at least $2$ and $n/m \geq m \geq 2$, so both factors are non-units. In step 3, $\lvert b \rvert \leq \sqrt{m/\lvert d \rvert}$ and $a = \pm\sqrt{m - \lvert d \rvert b^2}$, so the loop is short.

The package `quadint` writes an element $a + b\sqrt d$ as a pair of `int64` values. The norm and the unit test are one line each:

```go file=examples/A4/quadint/quadint.go region=norm
// Conj returns the conjugate a - b√d of x = a + b√d.
func (r Ring) Conj(x Elem) Elem { return Elem{x.A, -x.B} }

// Norm returns N(x) = x * Conj(x) = a² - db².
func (r Ring) Norm(x Elem) int64 { return x.A*x.A - r.D*x.B*x.B }

// IsUnit reports whether x is a unit: N(x) = ±1, with inverse ±Conj(x).
func (r Ring) IsUnit(x Elem) bool {
    n := r.Norm(x)
    return n == 1 || n == -1
}
```

The loop follows the steps of the algorithm. The method `OfNorm` lists the elements of norm $m$, `Div` makes the test of step 4, and `Canon` picks one element from each set $\{uy : u \text{ a unit}\}$:

```go file=examples/A4/quadint/quadint.go region=factor
for m := int64(2); m*m <= n; m++ { // N(y) <= N(z), so N(y)^2 <= N(x)
    if n%m != 0 {
        continue
    }
    for _, y := range r.OfNorm(m) {
        z, ok := r.Div(x, y)
        if !ok {
            continue // N(y) | N(x), but y does not divide x
        }
        cy, cz := r.Canon(y), r.Canon(z)
        key := [2]Elem{cy, cz}
        if less(cz, cy) {
            key = [2]Elem{cz, cy}
        }
        if seen[key] {
            continue
        }
        seen[key] = true
        q, _ := r.Div(x, cy)
        out = append(out, [2]Elem{cy, q})
    }
}
```

::: example ex:idom-six (The two factorizations of 6)
Let $d = -5$ and $x = 6$, so $n = 36$. The divisors $m$ with $m^2 \leq 36$ are $2, 3, 4, 6$. No element has norm $2$ or $3$, since $a^2 + 5b^2$ takes neither value. The elements of norm $4$ are $\pm 2$, and $6 = 2 \cdot 3$. The elements of norm $6$ are $\pm 1 \pm \sqrt{-5}$. For $y = 1 + \sqrt{-5}$, $x\bar y = 6 - 6\sqrt{-5}$, and $6$ divides both coefficients, so $z = 1 - \sqrt{-5}$. The other three give the same pair up to order and signs. So the algorithm returns two pairs:
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) . $$
The program finds the same two pairs. For $x = 9$ it finds $9 = 3 \cdot 3 = (2 + \sqrt{-5})(2 - \sqrt{-5})$. For $x = 2$, $3$ and $1 \pm \sqrt{-5}$ it finds no pair, since their norms $4$, $9$ and $6$ would need a factor of norm $2$ or $3$.
:::

So $2$, $3$ and $1 \pm \sqrt{-5}$ cannot be split further, and $6$ is a product of such elements in two ways. These two factorizations do not differ by units only, since the norms $4$ and $9$ of $2$ and $3$ differ from the norm $6$ of $1 \pm \sqrt{-5}$. Chapter 4 makes this precise: $\mathbb{Z}[\sqrt{-5}]$ is a domain without unique factorization.

::: remark rem:idom-other-rings (Other quadratic rings)
The ring $\mathbb{Z}[\sqrt d]$ is not always the best ring of its kind. For $d = -3$, the number $\omega = (-1 + \sqrt{-3})/2$ is a root of $x^2 + x + 1$, in the same way as $i$ is a root of $x^2 + 1$, but $\omega$ does not lie in $\mathbb{Z}[\sqrt{-3}]$. The ring of the numbers $a + b\omega$ is larger, and it behaves better. The same happens for every $d$ with $d \equiv 1 \pmod 4$.
:::

::: check chk:idom-quadratic
1. Compute $(2 + \sqrt 3)(5 - 2\sqrt 3)$ and the norms of the two factors and of the product.
2. Find all elements of norm $9$ in $\mathbb{Z}[\sqrt{-5}]$.
3. Find the inverse of $3 + 2\sqrt 2$ in $\mathbb{Z}[\sqrt 2]$, and write it as a power of $1 + \sqrt 2$.
4. Does $1 + \sqrt{-5}$ divide $3$ in $\mathbb{Z}[\sqrt{-5}]$? Use the norm.
:::

## Pell's equation {#sec:idom-pell-link link=T1}

The number theory volume studies the units of $\mathbb{Z}[\sqrt d]$ for $d > 1$ under another name. The [[pell-equation|Pell equation]] $x^2 - dy^2 = 1$ (@def:pell-equation) asks for the elements $x + y\sqrt d$ of norm $1$, which are units by @prop:idom-units-norm. That volume finds a least solution greater than $1$ with continued fractions, and it proves that all solutions are $\pm \varepsilon^n$ (@thm:pell-all-solutions), by the argument of @prop:idom-sqrt2-units. Its fundamental solution (@def:pell-fundamental) has norm $1$. So for $d = 2$ it is $\varepsilon^2 = 3 + 2\sqrt 2$, the square of the least unit $1 + \sqrt 2$ of norm $-1$.
