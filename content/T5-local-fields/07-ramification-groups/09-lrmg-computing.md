---
title: Reading the breaks from a polynomial
---

The definition of the ramification groups speaks of automorphisms. In practice a field is given by a polynomial, and the automorphisms are not known. For a totally ramified extension the Newton polygon still shows all breaks.

Let $L/K$ be totally ramified of degree $n$, and let $g(x) = \sum_i a_ix^i$ be the minimal polynomial of a uniformizer $\Pi$. It is an Eisenstein polynomial. We consider
$$ h(x) = \frac{g(\Pi x + \Pi)}{\Pi^n} = \sum_{j = 1}^n c_jx^j . $$ {#eq:lrmg-shifted}
Its roots are the numbers $\frac{\Pi'}\Pi - 1$ for the conjugates $\Pi'$ of $\Pi$. So $0$ is a root, and it is a simple one if $L/K$ is separable. The Newton polygon of the points $(j, v_L(c_j))$ with $1 \leq j \leq n$ is the *ramification polygon* of $g(x)$.

::: proposition prop:lrmg-ramification-polygon (The ramification polygon) {lean="none: the statement uses the ramification polygon, which this library has not stated yet"}
Let $L/K$ be totally ramified and separable of degree $n$.

1. For $1 \leq j \leq n$
$$ v_L(c_j) = \min_{j \leq i \leq n} \Bigl( n\,v_K\bigl( \tbinom ij a_i \bigr) + i - n \Bigr) . $$ {#eq:lrmg-polygon-points}
2. If $L/K$ is Galois with the group $G$, then all slopes of the polygon are whole numbers $\leq 0$. For $m \geq 0$ the side with the slope $-m$ has the length $\lvert G_m \rvert - \lvert G_{m + 1} \rvert$. If there is no such side, then $G_m = G_{m + 1}$.
:::

::: proof
*Part 1.* We expand $a_i(\Pi x + \Pi)^i = a_i\Pi^i(x + 1)^i$ and get
$$ c_j = \sum_{i = j}^n \binom ij a_i\Pi^{i - n} . $$
The number $\binom ij a_i$ lies in $K$, so its valuation $v_L$ is a multiple of $n$ or $\infty$. Hence the terms that are not $0$ have valuations in different classes modulo $n$. The smallest one is the valuation of the sum.

*Part 2.* The nonzero roots of $h(x)$ are the $n - 1$ numbers $\frac{\sigma(\Pi)}\Pi - 1$ with $\sigma \neq 1$. By @eq:lrmg-i-uniformizer such a number has the valuation $i_G(\sigma) - 1$. By @thm:lext-newton-polygon the side with the slope $-m$ of the polygon of $\frac{h(x)}x$ has as length the number of the roots of valuation $m$. The polygon of $h(x)$ is the same one, moved by $1$ to the right. And $i_G(\sigma) - 1 = m$ means $\sigma \in G_m$ and $\sigma \notin G_{m + 1}$.
:::

So no arithmetic in $L$ is necessary: the valuations of the coefficients and of the binomial coefficients are enough.

::: example ex:lrmg-polygon-eight (The polygon of $\mathbb{Q}_2(\zeta_8)$)
The minimal polynomial of $\zeta - 1$ is $(x + 1)^4 + 1 = x^4 + 4x^3 + 6x^2 + 4x + 2$. Here $n = 4$ and $v_L(2) = 4$. For $j = 2$ the terms are $a_2 = 6$ with $4 + 2 - 4 = 2$, $3a_3 = 12$ with $8 + 3 - 4 = 7$ and $6a_4 = 6$ with $4$. So $v_L(c_2) = 2$. In the same way the four points are
$$ (1, 5), \quad (2, 2), \quad (3, 7), \quad (4, 0) . $$
The polygon has a side of length $1$ and slope $-3$ and a side of length $2$ and slope $-1$. So $\lvert G_4 \rvert = 1$, $\lvert G_3 \rvert = \lvert G_2 \rvert = 2$ and $\lvert G_1 \rvert = \lvert G_0 \rvert = 4$.
:::

If $L/K$ is not Galois, the polygon still has a meaning, but its slopes can be fractions.

::: example ex:lrmg-polygon-cubic (Two cubic fields over $\mathbb{Q}_3$)
For $g(x) = x^3 - 3$ only $a_3$ and $a_0$ are not $0$. So $c_1 = c_2 = 3$ and $c_3 = 1$, with the points $(1, 3)$, $(2, 3)$, $(3, 0)$. The polygon in @fig:lrmg-polygon has one side with the slope $-\frac32$. The two roots have the valuation $\frac32$ in the normalization of $L = \mathbb{Q}_3(\sqrt[3]3)$. The Galois closure $M$ has $e(M/L) = 2$. So they have the valuation $v_M = 3$, and this is the break $3$ of @ex:lrmg-s3.

For $g(x) = (x + 2)^3 - 2 = x^3 + 6x^2 + 12x + 6$ the points are $(1, 1)$, $(2, 2)$ and $(3, 0)$. The slope is $-\frac12$. In $M$ this gives the valuation $1$, again as in @ex:lrmg-s3.
:::

::: figure fig:lrmg-polygon {fig=t5-lrmg-polygon width=0.8}
The ramification polygon of $x^3 - 3$ over $\mathbb{Q}_3$. The points are $(1, 3)$, $(2, 3)$ and $(3, 0)$. The only side has the length $2$ and the slope $-\frac32$. So $x^3 - 3$ does not give a Galois extension of $\mathbb{Q}_3$.
:::

::: algorithm alg:lrmg-breaks (Orders of the ramification groups)
Input: an Eisenstein polynomial $g(x) = \sum_i a_ix^i$ of degree $n$ whose root generates a Galois extension $L/K$. Output: the orders of $G_0, G_1, \dots$ until the first $1$.

1. For $j = 1, \dots, n$ compute $v_L(c_j)$ by @eq:lrmg-polygon-points.
2. Find the sides of the lower convex hull of the points $(j, v_L(c_j))$, by @alg:lext-newton-polygon.
3. If a slope is not a whole number, stop: the extension is not Galois.
4. For $m = 0, 1, 2, \dots$ let $\lvert G_m \rvert$ be $1$ plus the lengths of all sides with a slope $\leq -m$. Stop after the first $1$.
:::

The test in step 3 finds some errors in the input and not all. The field $\mathbb{Q}_2(\sqrt[4]2)$ is not Galois over $\mathbb{Q}_2$, but the points of $x^4 - 2$ are $(1, 8)$, $(2, 4)$, $(3, 8)$, $(4, 0)$, with the whole slopes $-4$ and $-2$.

If $L/K$ is not totally ramified, we use an Eisenstein polynomial over the field $L_0$. The groups $G_m$ with $m \geq 0$ do not change.

```go file=examples/T5/ramify/ramify.go region=polygon
// Side is a side of the ramification polygon. Its slope is -Num/Den, and Len
// roots of the polynomial g(Pi x + Pi) have the valuation Num/Den.
type Side struct{ Num, Den, Len int }

// Points returns the valuations v_L(c_j) for j = 1, ..., n, where c_j is the
// coefficient of x^j in g(Pi x + Pi)/Pi^n. The polynomial g has the
// coefficients a[0], ..., a[n], and it is an Eisenstein polynomial for p.
func Points(p int64, a []*big.Int) []int {
    n := len(a) - 1
    c := make([]int, n+1)
    for j := 1; j <= n; j++ {
        c[j] = inf
        for i := j; i <= n; i++ {
            b := new(big.Int).Binomial(int64(i), int64(j))
            if v := val(b.Mul(b, a[i]), p); v < inf {
                c[j] = min(c[j], n*v+i-n)
            }
        }
    }
    return c[1:]
}

// Polygon returns the sides of the lower convex hull, from left to right.
func Polygon(c []int) []Side {
    var out []Side
    for j := 0; j+1 < len(c); {
        k := j + 1
        for i := k + 1; i < len(c); i++ { // the smallest slope, and the longest side
            if (c[i]-c[j])*(k-j) <= (c[k]-c[j])*(i-j) {
                k = i
            }
        }
        out = append(out, Side{c[j] - c[k], k - j, k - j})
        j = k
    }
    return out
}
```

```go file=examples/T5/ramify/ramify.go region=orders
// Orders returns the orders of G_0, G_1, ..., up to the first group of order 1.
// It fails if a slope is not a whole number: then the field is not Galois.
func Orders(p int64, a []*big.Int) ([]int, error) {
    g := []int{len(a) - 1}
    sides := Polygon(Points(p, a))
    for m := 1; g[m-1] > 1; m++ {
        order := 1
        for _, s := range sides {
            if s.Num%s.Den != 0 {
                return nil, fmt.Errorf("ramify: slope -%d/%d, not a Galois extension", s.Num, s.Den)
            }
            if s.Num >= m*s.Den {
                order += s.Len
            }
        }
        g = append(g, order)
    }
    return g, nil
}
```

The second algorithm computes Herbrand's function from the orders. We use exact fractions.

::: algorithm alg:lrmg-herbrand (Herbrand's function)
Input: the orders $g_0 \geq g_1 \geq \dots \geq g_s = 1$ of $G_0, \dots, G_s$, and a fraction $u \geq 0$. Output: $\varphi_{L/K}(u)$, or $\psi_{L/K}(v)$ for a given $v \geq 0$.

1. For $\varphi_{L/K}(u)$ go through the intervals from $m - 1$ to $m$ with $m = 1, 2, \dots$ until $u$ is reached. A part of length $\lambda$ adds $\lambda\frac{g_m}{g_0}$. After the last group the slope is $\frac1{g_0}$.
2. For $\psi_{L/K}(v)$ go through the same intervals. While the rest of $v$ is larger than $\frac{g_m}{g_0}$ and $g_m > 1$, subtract it and add $1$ to the result. At the end add the rest times $\frac{g_0}{g_m}$.
:::

```go file=examples/T5/ramify/ramify.go region=herbrand
// Phi returns Herbrand's function at u. The orders of G_0, G_1, ... are g, and
// the last one is 1.
func Phi(g []int, u *big.Rat) *big.Rat {
    if u.Sign() <= 0 {
        return new(big.Rat).Set(u)
    }
    sum, rest := new(big.Rat), new(big.Rat).Set(u)
    one := big.NewRat(1, 1)
    for m := 1; rest.Sign() > 0; m++ {
        step, slope := rest, big.NewRat(1, int64(g[0]))
        if m < len(g)-1 {
            slope = big.NewRat(int64(g[m]), int64(g[0]))
            if rest.Cmp(one) > 0 {
                step = one
            }
        }
        sum.Add(sum, new(big.Rat).Mul(step, slope))
        rest = new(big.Rat).Sub(rest, step)
    }
    return sum
}

// Psi returns the inverse of Phi at v.
func Psi(g []int, v *big.Rat) *big.Rat {
    if v.Sign() <= 0 {
        return new(big.Rat).Set(v)
    }
    u, rest := new(big.Rat), new(big.Rat).Set(v)
    for m := 1; ; m++ {
        order := 1
        if m < len(g) {
            order = g[m]
        }
        slope := big.NewRat(int64(order), int64(g[0]))
        if order == 1 || rest.Cmp(slope) <= 0 {
            return u.Add(u, new(big.Rat).Quo(rest, slope))
        }
        rest.Sub(rest, slope)
        u.Add(u, big.NewRat(1, 1))
    }
}
```

The tests compare the orders for $\mathbb{Q}_p(\zeta_{p^n})$ with @prop:lrmg-cyclotomic for all $p^n \leq 128$ with $p \leq 11$. For the largest degree, $p^n = 121$, the polynomial has the degree $110$. They also check the formula for towers, and find the norm groups of the seven quadratic extensions of $\mathbb{Q}_2$ by a search for $x$ and $y$ modulo $2^{10}$.

::: check chk:lrmg-computing
1. Compute the ramification polygon of $x^2 - 2x - 2$ over $\mathbb{Q}_2$. Which field is it?
2. Show that $c_n = 1$, and that $v_L(c_1) = v_L(g'(\Pi)) - (n - 1)$.
3. Which orders $g_0, g_1, \dots$ belong to $\varphi(1) = 1$, $\varphi(3) = \frac32$ and the slope $\frac18$ after $3$?
:::
