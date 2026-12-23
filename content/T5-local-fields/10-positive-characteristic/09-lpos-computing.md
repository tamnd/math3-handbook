---
title: Computing in the right column
---

Exact computation is easier in $\mathbb{F}_q[t]$ than in $\mathbb{Z}$, because there are no carries and the coefficients do not grow. This section has two algorithms: the reduced form of @sec:lpos-artin-schreier and the L-function of @sec:lpos-zeta. The programs are for $q = p$. For $q = p^f$ only the arithmetic of the constants changes.

## The reduced form

::: algorithm alg:lpos-reduce (Reduced form of a right side)
Input: $a \in \mathbb{F}_q((t))$ with a pole of order at most $N$. Output: the reduced element of the class of $a$ in $K/\wp(K)$.

1. Omit all terms with positive powers of $t$.
2. For $i = N, N - 1, \dots, 1$: if $p \mid i$, then add $c$ with $c^p = a_{-i}$ to the coefficient of $t^{-i/p}$, and set $a_{-i} = 0$. For $q = p^f$ we have $c = a_{-i}^{p^{f - 1}}$.
3. Replace the constant $a_0$ by $\operatorname{Tr}(a_0)c_0$.
:::

The algorithm is the proof of @thm:lpos-artin-schreier. The loop goes from large to small $i$, so a term that moves from $i$ to $\frac ip$ is looked at again. For $q = p$ we have $c = a_{-i}$ and $\operatorname{Tr}(a_0) = a_0$.

```go file=examples/T5/funcfield/funcfield.go region=reduce
// Reduce returns the reduced element in the class of a modulo z^p - z over
// F_p((t)). The entry i of a and of the result is the coefficient of t^(-i).
// The terms with positive powers of t do not change the class.
func Reduce(p int, a []int) []int {
    r := append([]int{0}, a...)[1:]
    for i := len(r) - 1; i > 0; i-- {
        if i%p == 0 {
            r[i/p] = (r[i/p] + r[i]) % p
            r[i] = 0
        }
    }
    return trim(r)
}

// Break returns the break m of y^p - y = a and the exponent of the different.
// It returns -1, 0 for an unramified extension of degree p, and ok = false if
// the equation has its roots in F_p((t)).
func Break(p int, a []int) (m, d int, ok bool) {
    r := Reduce(p, a)
    switch len(r) {
    case 0:
        return 0, 0, false
    case 1:
        return -1, 0, true
    }
    m = len(r) - 1
    return m, (p - 1) * (m + 1), true
}
```

The break is $-1$ for an unramified extension, because the first break of the group $G_{-1} = G$ is then at $-1$. If the reduced form is $0$, the equation has its roots in $K$, and there is no extension.

## Symbols and L-functions

@cor:lpos-jacobi gives an algorithm for $\left(\frac ab\right)$ that never factors a polynomial. It is the algorithm of the greatest common divisor with a sign.

::: example ex:lpos-symbol-steps (The steps for one symbol)
Let $q = 5$, $a = t^3 + 2$ and $b = t^4 + t + 1$. Now $\frac{q - 1}2 = 2$ is even, so there is no sign from reciprocity. Only leading coefficients at an odd degree of the lower entry matter.

1. The degree of $a$ is smaller than that of $b$, and $a$ is monic. So $\left(\frac ab\right) = \left(\frac ba\right)$. We have $t^4 = t \cdot t^3 \equiv -2t$ modulo $a$. So $b \equiv -t + 1 = -(t - 1)$.
2. The lower entry $a$ has the odd degree $3$, and $\chi(-1) = 1$. So $\left(\frac ba\right) = \left(\frac{t - 1}{t^3 + 2}\right) = \left(\frac{t^3 + 2}{t - 1}\right)$.
3. At $t = 1$ the value of $t^3 + 2$ is $3$, and $\chi(3) = -1$.

So $\left(\frac ab\right) = -1$. We did not ask if $b$ is irreducible. If it is, then $a$ is not a square modulo $b$. If it is not, this holds too, because the symbol is $-1$ for some prime factor of $b$.
:::

::: algorithm alg:lpos-l-function (L-function by counting)
Input: an odd $q$ and a squarefree $g \in \mathbb{F}_q[t]$ of degree $n \geq 1$. Output: the coefficients $a_0, \dots, a_{n - 1}$ of $L(u, g)$.

1. For $m = 0, \dots, n - 1$ go through the $q^m$ monic polynomials $a$ of degree $m$.
2. Compute $\left(\frac ga\right)$: divide the upper entry by the lower one, take out the leading coefficient by @eq:lpos-constant, exchange the two entries by @cor:lpos-jacobi, and repeat until the lower entry is $1$. If a remainder is $0$, the symbol is $0$.
3. $a_m$ is the sum of these symbols.
:::

```go file=examples/T5/funcfield/funcfield.go region=symbol
// Chi returns 1, -1 or 0 if c is a nonzero square, no square, or 0 in F_p.
func Chi(p, c int) int {
    if c = power(p, c, (p-1)/2); c == p-1 {
        return -1
    }
    return c
}

// Symbol returns the quadratic symbol (a/b) for a monic polynomial b.
func Symbol(p int, a, b Poly) int {
    s := 1
    for b.Deg() > 0 {
        a = Rem(p, a, b)
        if len(a) == 0 {
            return 0
        }
        c := a[len(a)-1]
        if b.Deg()%2 == 1 {
            s *= Chi(p, c)
        }
        if (p-1)/2%2 == 1 && a.Deg()%2 == 1 && b.Deg()%2 == 1 {
            s = -s
        }
        a, b = b, Mul(p, a, Poly{inverse(p, c)})
    }
    return s
}
```

```go file=examples/T5/funcfield/funcfield.go region=lfunction
// LFunction returns the coefficients of L(u, g) for a squarefree polynomial g
// of degree n >= 1 over F_p with odd p.
func LFunction(p int, g Poly) []int {
    l := make([]int, max(1, g.Deg()))
    for m := range l {
        Monic(p, m, func(a Poly) { l[m] += Symbol(p, g, a) })
    }
    return l
}

// Monic calls f for each monic polynomial of degree m. The argument is valid
// only during the call.
func Monic(p, m int, f func(Poly)) {
    a := make(Poly, m+1)
    a[m] = 1
    for {
        f(a)
        i := 0
        for i < m && a[i] == p-1 {
            a[i] = 0
            i++
        }
        if i == m {
            return
        }
        a[i]++
    }
}
```

By @prop:lpos-zeta the coefficients from $n$ on are $0$, so the sum is finite and exact. The number of steps is about $q^{n - 1}$. For a curve $y^2 = g(x)$ over a large field this is too slow. There are much faster ways, and T4 returns to them.

::: example ex:lpos-all-cubics (All cubic polynomials)
Over $\mathbb{F}_3$ there are $27 - 9 = 18$ monic squarefree polynomials of degree $3$, and over $\mathbb{F}_5$ there are $125 - 25 = 100$. In all cases $a_2 = q$. The table shows how often each $a_1$ occurs.

| $a_1$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| over $\mathbb{F}_3$ | $0$ | $1$ | $3$ | $3$ | $4$ | $3$ | $3$ | $1$ | $0$ |
| over $\mathbb{F}_5$ | $5$ | $10$ | $15$ | $10$ | $20$ | $10$ | $15$ | $10$ | $5$ |

The table is symmetric. If $c$ is not a square and $g$ is monic of degree $3$, then $g^*(x) = c^3g(\frac xc)$ is monic too, and $\chi(g^*(x)) = -\chi(g(\frac xc))$. So $a_1$ changes its sign.

A quadratic polynomial $1 + a_1u + qu^2$ has both zeros on the circle of radius $q^{-1/2}$ exactly if $a_1^2 \leq 4q$. This means $\lvert a_1 \rvert \leq 3$ for $q = 3$ and $\lvert a_1 \rvert \leq 4$ for $q = 5$. The table reaches both bounds, and it never passes them.
:::

## The polynomials of Carlitz

The package also has a function for $C_a(x)$. A polynomial $\sum g_ix^{q^i}$ is a list of polynomials $g_i$ in $t$. For the composition we need only the rule $(gx^{q^j})^{q^i} = g^{q^i}x^{q^{i + j}}$.

```go file=examples/T5/funcfield/funcfield.go region=carlitz
// Carlitz returns the coefficients of C_a(x) over F_p[t]. The entry i belongs
// to x^(p^i).
func Carlitz(p int, a Poly) []Poly {
    sum := make([]Poly, len(a))
    pow := []Poly{{1}} // C_1(x) = x
    for i, c := range a {
        for j, g := range pow {
            sum[j] = Add(p, sum[j], Mul(p, Poly{c}, g))
        }
        if i < a.Deg() {
            pow = Compose(p, []Poly{{0, 1}, {1}}, pow)
        }
    }
    return sum
}

// Compose returns f(g(x)) for two polynomials in x, x^p, x^(p^2), ...
func Compose(p int, f, g []Poly) []Poly {
    r := make([]Poly, len(f)+len(g)-1)
    for i, a := range f {
        for j, b := range g {
            for range i {
                b = Frobenius(p, b)
            }
            r[i+j] = Add(p, r[i+j], Mul(p, a, b))
        }
    }
    return r
}

// Frobenius returns a^p.
func Frobenius(p int, a Poly) Poly {
    if len(a) == 0 {
        return nil
    }
    r := make(Poly, p*a.Deg()+1)
    for i, c := range a {
        r[p*i] = c
    }
    return r
}
```

The tests check the reciprocity law for all pairs of monic irreducible polynomials of degree at most $3$ over $\mathbb{F}_3$ and $\mathbb{F}_5$, with symbols from Euler's criterion. They check $C_{ab}(x) = C_a(C_b(x))$ for all monic $a$ and $b$ of degree at most $2$ over $\mathbb{F}_2$ and $\mathbb{F}_3$, and part 3 of @lem:lpos-carlitz up to degree $4$. One more test goes through all residues modulo $16$ in Terjanian's form $h$.

::: check chk:lpos-computing
1. What does @alg:lpos-reduce give for $t^{-8} + t^{-6} + t^{-5} + t^{-4}$ over $\mathbb{F}_2$? Find the break and the exponent of the different.
2. Compute $\left(\frac{t^2 + t + 2}{t^3 + 2t + 1}\right)$ over $\mathbb{F}_3$ with the steps of @alg:lpos-l-function.
3. Use the table to find the largest and the smallest number of solutions of $y^2 = g(x)$ in $\mathbb{F}_5^2$ for a monic squarefree $g$ of degree $3$.
:::
