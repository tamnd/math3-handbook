---
title: Computing to a precision
---

## One type for two rings

A computer stores $x \in \mathcal{O}_K$ as its first $N$ digits, that is, as a class modulo $\pi^N$. By @prop:lcmp-limit sums and products of classes are defined. For $\mathbb{Z}_p$ and $\mathbb{F}_p[[t]]$ one program does both. It computes the sums $\sum_{i + j = n} x_iy_j$ and turns them into digits. The only difference is the carry, as in @fig:lcmp-opening.

```go file=examples/T5/completion/completion.go region=ring
// Ring is Z_p if Carry is true and F_p[[t]] if it is false.
type Ring struct {
    P     int
    Carry bool
}

// Elem holds the first digits of an element. Its length is the precision.
type Elem []int

// digits turns a list of sums, one for each power of the uniformizer, into digits.
func (r Ring) digits(sums []int) Elem {
    x, carry := make(Elem, len(sums)), 0
    for n, s := range sums {
        s += carry
        x[n] = ((s % r.P) + r.P) % r.P
        if r.Carry {
            carry = (s - x[n]) / r.P
        }
    }
    return x
}

// Mul returns the product to the smaller of the two precisions.
func (r Ring) Mul(x, y Elem) Elem {
    sums := make([]int, min(len(x), len(y)))
    for i := range sums {
        for j := range len(sums) - i {
            sums[i+j] += x[i] * y[j]
        }
    }
    return r.digits(sums)
}
```

For $\mathbb{F}_q[[t]]$ with $q = p^d$ only the arithmetic of single digits changes: they are elements of $\mathbb{F}_q$ instead of numbers modulo $p$.

What about the inverse? By @eq:lcmp-inverse-distance units with $\lvert x - y \rvert \leq \lvert \pi \rvert^N$ have $\lvert x^{-1} - y^{-1} \rvert = \lvert x - y \rvert \leq \lvert \pi \rvert^N$. So the first $N$ digits of a unit determine the first $N$ digits of its inverse, and no digit is lost.

## The inverse by doubling

We could find the digits of $u^{-1}$ one by one, as in @sec:lcmp-opening. It is faster to double their number in each step.

::: algorithm alg:lcmp-inverse (Inverse of a unit)
1. given the first $N$ digits of a unit $u \in \mathcal{O}_K$
2. find $w \in S$ with $uw \equiv 1 \pmod \pi$, and put $n = 1$
3. while $n < N$: replace $n$ by $\min(2n, N)$, and then $w$ by $w(2 - uw)$ modulo $\pi^n$
4. output $w$, the first $N$ digits of $u^{-1}$
:::

::: proposition prop:lcmp-inverse (The number of digits doubles)
If $uw \equiv 1 \pmod{\pi^n}$, then $w' = w(2 - uw)$ satisfies $uw' \equiv 1 \pmod{\pi^{2n}}$. So the algorithm is correct, and step 3 runs $\lceil \log_2 N \rceil$ times.
:::

::: proof
Let $uw = 1 + h$ with $\lvert h \rvert \leq \lvert \pi \rvert^n$. Then $uw' = (1 + h)(1 - h) = 1 - h^2$, and $\lvert h^2 \rvert \leq \lvert \pi \rvert^{2n}$. The reduction modulo $\pi^n$ in step 3 changes $uw$ by a multiple of $\pi^n$ only. After $r$ rounds $n = \min(2^r, N)$.
:::

::: lean prop:lcmp-inverse
:::

```go file=examples/T5/completion/completion.go region=inverse
// Inverse returns 1/u to the precision of u. Each round doubles the number of correct digits.
func (r Ring) Inverse(u Elem) (Elem, error) {
    if len(u) == 0 || u[0] == 0 {
        return nil, errors.New("not a unit")
    }
    w := Elem{invMod(u[0], r.P)}
    for len(w) < len(u) {
        n := min(2*len(w), len(u))
        w = append(w, make(Elem, n-len(w))...)
        uw := r.Mul(u[:n], w)
        w = r.Mul(w, r.Add(r.Int(2, n), r.Neg(uw)))
    }
    return w, nil
}
```

::: example ex:lcmp-inverse (One inverse in each ring)
Let $u = 3$ in $\mathbb{Z}_5$. We start with $w = 2$, since $3 \cdot 2 = 6 = 1 + 5$. The next value is $2(2 - 6) = -8 \equiv 17 \pmod{25}$, and $3 \cdot 17 = 51 = 1 + 2 \cdot 25$. The next one is $17(2 - 51) = -833 \equiv 417 \pmod{625}$, and $3 \cdot 417 = 1251 = 1 + 2 \cdot 625$. The digits of 417 are $2, 3, 1, 3$, as in @ex:lcmp-digit-sets.

Let $u = 1 + t + t^2$ in $\mathbb{F}_2[[t]]$. In characteristic 2 the step is $w \mapsto -uw^2 = uw^2$. It gives $1$, then $1 + t$ modulo $t^2$, then $(1 + t + t^2)(1 + t^2) \equiv 1 + t + t^3$ modulo $t^4$. These are the digits $1, 1, 0, 1$ of @ex:lcmp-fibonacci.
:::

@fig:lcmp-inverse compares the algorithm with the method that finds one digit in each step.

::: figure fig:lcmp-inverse {fig=t5-lcmp-inverse width=0.8}
The number of correct digits of $\frac13$ in $\mathbb{Z}_5$ after each step, on a logarithmic scale. Both methods start with $w = 2$. The points on the straight line belong to @alg:lcmp-inverse, and those on the lower curve to the method that finds one digit in each step.
:::

For 1,000 digits the doubling needs 10 steps. The last step has two multiplications of elements with 1,000 digits, and all steps before it together cost less than the last one. For $x = \pi^mu$ we store $m$ and the digits of $u$. Then $x^{-1} = \pi^{-m}u^{-1}$ has as many known digits as $x$.

::: pitfall pit:lcmp-cancel (Digits are lost by subtraction)
Let $x$ and $y$ be units that are known modulo $\pi^N$, with the same first $m$ digits. Then $x - y = \pi^mz$, and $z$ is known modulo $\pi^{N - m}$ only. In $\mathbb{Q}_5$ let $x = 1 + 5^3$ and $y = 1$ be known modulo $5^4$. The difference is $5^3z$, and of $z$ we know one digit. So $\frac{1}{x - y}$ has one known digit, although $x$ and $y$ have four.
:::

::: check chk:lcmp-computing
1. Use the algorithm to find $\frac17$ in $\mathbb{Z}_3$ modulo $3^4$.
2. How many rounds does step 3 need for 50 digits?
3. What does the algorithm do if $u$ is not a unit?
:::
