---
title: Computing
---

The formulas and the classification are short programs. The first one finds the symbol.

::: algorithm alg:lqfm-hilbert (Hilbert symbol)
Input: nonzero whole numbers $a$ and $b$, and a place $v$ of $\mathbb{Q}$. Output: $(a, b)_v$.

1. If $v = \infty$, return $-1$ if $a < 0$ and $b < 0$, and $1$ if not.
2. Let $v = p$. Divide by $p$ as often as possible, and write $a = p^\alpha u$ and $b = p^\beta w$.
3. If $p = 2$, find $u$ and $w$ modulo $8$, and return the sign of @eq:lqfm-two.
4. If $p$ is odd, start with $s = (-1)^{\alpha\beta(p - 1)/2}$. If $\beta$ is odd, multiply $s$ by $\left(\frac up\right)$. If $\alpha$ is odd, multiply $s$ by $\left(\frac wp\right)$. Return $s$.
:::

The symbol $\left(\frac up\right)$ is the class of $u^{(p - 1)/2}$ modulo $p$, and repeated squaring needs about $\log_2 p$ steps. For fractions we use $\left( \frac mn, b \right) = (mn, b)$. The numbers $a$ and $b$ do not have to be factored. But to find all bad places of an equation over $\mathbb{Q}$ we need the primes that divide the coefficients.

```go file=examples/T5/hilbert/hilbert.go region=symbol
// Symbol returns the Hilbert symbol (a, b) at the place p.
func Symbol(a, b, p int64) int {
    if p == Inf {
        if a < 0 && b < 0 {
            return -1
        }
        return 1
    }
    v, u := split(a, p)
    w, t := split(b, p)
    if p == 2 {
        e := func(u int64) int { return int(u&3) / 2 }       // 0 for 1, 5 and 1 for 3, 7
        o := func(u int64) int { return (int(u&7) + 1) / 4 } // even for 1, 7 and odd for 3, 5
        return sign(e(u)*e(t) + v*o(t) + w*o(u))
    }
    s := sign(v * w * int((p-1)/2))
    if w%2 == 1 {
        s *= legendre(u, p)
    }
    if v%2 == 1 {
        s *= legendre(t, p)
    }
    return s
}
```

The second program decides if a form has a zero. It needs only the rank, $d$ and $\varepsilon$.

::: algorithm alg:lqfm-isotropic (Does the form have a zero?)
Input: nonzero whole numbers $a_1, \dots, a_n$ and a prime $p$. Output: yes if $Q = \langle a_1, \dots, a_n \rangle$ has a nontrivial zero over $\mathbb{Q}_p$, and no if not.

1. If $n = 1$, return no. If $n \geq 5$, return yes.
2. Start with $d = 1$ and $\varepsilon = 1$. For $i = 1, \dots, n$ replace $\varepsilon$ by $\varepsilon \cdot (d, a_i)_p$, and then $d$ by the class of $d\,a_i$.
3. If $n = 2$, return yes exactly for $d = -1$ in $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$.
4. If $n = 3$, return yes exactly for $\varepsilon = (-1, -d)_p$.
5. If $n = 4$, return yes exactly for $d \neq 1$ or $\varepsilon = (-1, -1)_p$.
:::

Step 2 is correct, because $\prod_{i < j}(a_i, a_j)$ is the product of the symbols $(a_1 \cdots a_{j - 1}, a_j)$. Apart from the first symbol $(1, a_1) = 1$ it needs $n - 1$ symbols and not $\frac{n(n - 1)}2$. In the program `Class` returns a small number in the square class, so two classes are equal exactly if the numbers are equal.

```go file=examples/T5/hilbert/hilbert.go region=isotropic
// Invariants returns the class of the discriminant and the Hasse invariant.
func Invariants(a []int64, p int64) (d int64, eps int) {
    d, eps = 1, 1
    for _, c := range a {
        eps *= Symbol(d, c, p)
        d = Class(d*Class(c, p), p)
    }
    return d, eps
}

// Isotropic says if the form has a zero over Q_p, for a prime p.
func Isotropic(a []int64, p int64) bool {
    d, eps := Invariants(a, p)
    switch len(a) {
    case 0, 1:
        return false
    case 2:
        return d == Class(-1, p)
    case 3:
        return eps == Symbol(-1, -d, p)
    case 4:
        return d != 1 || eps == Symbol(-1, -1, p)
    }
    return true
}
```

The same two numbers decide if two forms are equivalent, by @thm:lqfm-classification.

## Finding a zero

A zero in $\mathbb{Q}_p$ has infinitely many digits, so we ask for the first digits. When is a solution of a congruence good enough?

::: proposition prop:lqfm-lifting (From a congruence to a zero) {lean="none: the proof needs Hensel's lemma in several unknowns, which Mathlib does not have"}
Let $a_1, \dots, a_n \in \mathbb{Z}_p$ have the valuation $0$ or $1$, let $Q = \langle a_1, \dots, a_n \rangle$, and put $m = 3$ if $p$ is odd and $m = 5$ if $p = 2$. Let $x \in \mathbb{Z}_p^n$ with $Q(x) \equiv 0 \pmod{p^m}$, and let $x_j$ be a unit. Then there is a $\xi \in \mathbb{Z}_p$ with $\xi \equiv x_j \pmod{p^{m - 2}}$ such that $Q$ is $0$ if we replace $x_j$ by $\xi$.

So $Q$ is isotropic over $\mathbb{Q}_p$ if and only if the congruence $Q(x) \equiv 0 \pmod{p^m}$ has a solution with a coordinate that is a unit.
:::

::: proof
Let $f(t) = a_jt^2 + \sum_{i \neq j}a_ix_i^2$. Then $f'(x_j) = 2a_jx_j$ has a valuation $s$ with $s \leq 1$ for odd $p$, and $s \leq 2$ for $p = 2$. In both cases $2s < m$, so $\lvert f(x_j) \rvert < \lvert f'(x_j) \rvert^2$. By @prop:lhen-newton there is a root $\xi$ with $v_p(\xi - x_j) = v_p(f(x_j)) - s \geq m - 2$.

If $Q$ has a nontrivial zero in $\mathbb{Q}_p^n$, we multiply it by a power of $p$ such that all coordinates are in $\mathbb{Z}_p$ and one is a unit. This is a solution of the congruence.
:::

Each form can be brought to this shape: we take squares of $p$ out of the entries. The proposition gives a second test for zeros, without symbols. With it we tested the programs for all forms of rank at most $4$ over $\mathbb{Q}_2$, $\mathbb{Q}_3$ and $\mathbb{Q}_5$. For $p = 2$ the search is short, because a square modulo $32$ is one of $0, 1, 4, 9, 16, 17, 25$. For odd $p$ we search modulo $p$ in the two unit forms of @cor:lqfm-two-parts. Then a square root to the wanted precision finishes the work.

::: example ex:lqfm-find-zero (A zero over $\mathbb{Q}_2$)
Let $Q = x^2 + 3y^2 + 5z^2$ over $\mathbb{Q}_2$. The discriminant is $15$, and its class is $7 = -1$. The Hasse invariant is $\varepsilon = (1, 3)(1, 5)(3, 5) = 1$. The condition for a zero is $\varepsilon = (-1, -d) = (-1, 1) = 1$, so there is a zero.

We try small numbers. With $y = 1$ and $z = 2$ we need $x^2 = -3 - 20 = -23$. Since $-23 \equiv 1 \pmod 8$, this is a square, and $(\sqrt{-23}, 1, 2)$ is a zero. We compute the root with Newton's method. The start is $x_0 = 3$, with $x_0^2 + 23 = 32$. The step is $x_{i + 1} = x_i - \frac{x_i^2 + 23}{2x_i}$:

| Step | $i = 0$ | $i = 1$ | $i = 2$ | $i = 3$ |
| --- | --- | --- | --- | --- |
| value of $v_2(x_i^2 + 23)$ | $5$ | $8$ | $14$ | $26$ |
| correct modulo | $2^4$ | $2^7$ | $2^{13}$ | $2^{25}$ |

For example $x_1 = 3 - \frac{32}6 = -\frac73 \equiv 83 \pmod{2^7}$, and $83^2 + 23 = 6912 = 2^8 \cdot 27$. Modulo $2^{13}$ the root is $5075$.
:::

The function `Root` in `examples/T5/hilbert` finds a square root to a given precision. For odd $p$ it uses Newton's method, and for $p = 2$ it finds the digits one after the other. The function `Zero` puts the parts together and returns a zero to the precision $p^n$. For $\langle 1, 1, 1, 1, 1 \rangle$ over $\mathbb{Q}_2$ it needs one square root, as in @ex:lqfm-sums-of-squares.

::: pitfall pit:lqfm-rational-zero (A zero in $\mathbb{Q}_p$ is not a rational zero)
The zero $(\sqrt{-23}, 1, 2)$ of $x^2 + 3y^2 + 5z^2$ has whole numbers as approximations: $5075^2 + 3 + 20$ is divisible by $2^{14}$. But the form has no rational zero, because it is positive on every nonzero vector of $\mathbb{R}^3$. No finite number of digits can prove that a rational zero exists.
:::

::: check chk:lqfm-computing
1. How many Legendre symbols does @alg:lqfm-hilbert need for $(2 \cdot 3^4 \cdot 7, 3^2 \cdot 5)$ at $p = 3$, at $p = 5$ and at $p = 7$? Find the three values.
2. Find a zero of $x^2 + y^2 + 3z^2$ over $\mathbb{Q}_7$ to the precision $7^2$.
3. Show with the form $\langle 2, 6 \rangle$ that @prop:lqfm-lifting is false for $p = 2$ if we replace $m = 5$ by $m = 3$.
:::
