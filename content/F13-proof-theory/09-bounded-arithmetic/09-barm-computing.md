---
title: Computing
---

"At most a polynomial number of steps" is a claim that one can test. The programs of this section carry out bounded recursions, count the steps, and read the class of a formula. They are in `examples/F13/bounded`.

## Recursion with a counter

::: algorithm alg:barm-recursion (Bounded recursion with a counter) {lean="none: the program in examples/F13/bounded checks it by tests"}
Input: functions $g$, $h$, $k$, numbers $\vec{x}$ and $z$, and a limit. Output: the value $f(\vec{x}, z)$ of @def:barm-bounded-recursion, and the number of steps.

1. Let $v = g(\vec{x})$.
2. For $j = 1, \dots, |z|$ let $z_j$ be the number that the first $j$ digits of $z$ form. Compute $h(\vec{x}, z_j, v)$ and $k(\vec{x}, z_j)$. The smaller one is the new $v$.
3. Give the value $v$. If the counter goes over the limit, stop with an error.

A *step* is one digit that is read or written by a basic function, or by the choice of the smaller number in line 2. A basic function pays two steps more in each call, one for reading and one for writing. Each choice in line 2 pays one step more.
:::

This is the loop from the first half of the proof of @thm:barm-cobham. In the program a function `Fn` has a method `At`, which computes a value and pays the steps to a meter `m`.

```go file=examples/F13/bounded/recursion.go region=rec
// Rec is the function f with f(x, 0) = g(x) and, for z > 0,
// f(x, z) = min(h(x, z, f(x, z/2)), k(x, z)).
func Rec(g, h, k Fn) Fn {
    n := g.Args
    must(h.Args == n+2 && k.Args == n+1, "wrong number of arguments")
    return Fn{n + 1, func(m *Meter, x []N) N {
        x, z := x[:n:n], x[n]
        v := g.At(m, x...)
        for j := z.BitLen() - 1; j >= 0; j-- {
            zj := new(big.Int).Rsh(z, uint(j)) // z without its last j digits
            next := h.At(m, append(x, zj, v)...)
            bound := k.At(m, append(x, zj)...)
            m.pay(zj.BitLen() + next.BitLen() + bound.BitLen())
            m.Rounds++
            if next.Cmp(bound) > 0 {
                next = bound
                m.Cuts++
            }
            v = next
        }
        return v
    }}
}
```

With `Comp` for the composition we can type in @ex:barm-addition as it stands. The result is right, but look at the price. For $5 + 3$ the program needs 48441 steps, and for $4999 + 4999$ it needs 113127300. The definition computes the shifts again for each digit, and it works with a number $w$ that has about $n^2$ digits. For all sums that we tried, the steps are below $10 (n + 2)^6$, where $n \le 13$ is the number of digits. We tried all $x, y < 32$, and for larger numbers only $4999 + 4999$ and $x + x$ and $(x + 1) + 1$ with $x = 63, 127, \dots, 4095$. The bound is a polynomial, as the theorem says. But a definition in $\mathcal{C}$ shows that a function is in $\mathsf{FP}$, and not how one should compute it.

## Two witness functions

For the programs from proofs we take larger building blocks. Sums, products and quotients of numbers with $a$ and $b$ digits now pay $a + b$ and $a \cdot b$ steps, as with the methods from school, and one step more for each operation. To put numbers side by side, or to read them again, costs their digits and one step more. Here is the function of @ex:barm-root-program.

```go file=examples/F13/bounded/witness.go region=root
// rootStep is the step g(x, (a, b)) of the text. Here a is the root of x/2
// and b is the root of x/4.
var rootStep = Fn{2, func(m *Meter, in []N) N {
    x, n := in[0], in[0].BitLen()
    v := m.unpack(n-1, 2, in[1])
    a, b := v[0], v[1]
    even := m.add(b, b)
    odd := m.add(even, big.NewInt(1))
    if m.less(x, m.mul(odd, odd)) {
        return m.pack(n, even, a)
    }
    return m.pack(n, odd, a)
}}

// Roots gives the roots of x and of x/2, side by side with |x| digits each.
var Roots = Rec(Zero(0), rootStep, Comp(Smash, Proj(0, 1), three))
```

The proof codes a pair of roots as $\langle a, b \rangle$. To take this code apart one needs a square root, which would be a strange thing to use here. So the program writes $a$ and $b$ side by side, with $|x|$ digits each. Then $x \mathbin{\#} 3$ is a bound.

The step for the greatest common divisor keeps the six numbers of @eq:barm-gcd-invariant in the same way.

```go file=examples/F13/bounded/witness.go region=euclid
// euclid has the numbers r, s, p, q, p1, q1 with a = p*r + q*s and
// b = p1*r + q1*s, and does one division.
var euclid = Fn{4, func(m *Meter, in []N) N {
    e := width(m, in[0], in[1])
    v := m.unpack(e, 6, in[3])
    r, s, p, q, p1, q1 := v[0], v[1], v[2], v[3], v[4], v[5]
    if s.Sign() == 0 {
        return in[3]
    }
    k, rest := m.quoRem(r, s)
    return m.pack(e, s, rest, m.add(m.mul(p, k), q), p, m.add(m.mul(p1, k), q1), p1)
}}
```

The tests compare the results with direct computation, for the root of each $x < 5000$, and for all pairs $b \le a < 200$ and four values of $b$ for each larger $a < 5000$. The cut-off never acts. The number of rounds is the length of the number on which we do the recursion.

| Function | Input | Rounds | Steps |
| --- | --- | --- | --- |
| root | 99999 | 17 | 3772 |
| root | 100 digits | 100 | 179871 |
| root | 200 digits | 200 | 1044746 |
| root | 400 digits | 400 | 6829492 |
| divisor | 252, 198 | 16 | 5463 |

The three long inputs are the numbers $2^n - 1$. If the length doubles, the steps for these numbers grow by a factor between 5 and 7. For a polynomial of degree 3 this factor comes near to 8. For all inputs that we tested, the steps are at most $(n + 3)^3$ for the root and $(n + 5)^3$ for the divisor, where $n$ is the number of digits of the input. The tests show this for these inputs only. For all inputs we have the proofs of @sec:barm-witnessing and @thm:barm-cobham.

## The class of a bounded formula

The last program is the counterpart of @alg:frag-classify. For a formula it finds numbers $s$ and $p$ such that the formula is equivalent to one in $\Sigma^b_s$ and to one in $\Pi^b_p$. An open formula has $s = p = 0$. A negation exchanges the numbers, and $\wedge$ and $\vee$ take the larger ones. A quantifier $\exists y \le t$ gives $s' = \max(1, s)$ and $p' = s' + 1$, and $\forall y \le t$ gives the same with the roles exchanged. This is @lem:barm-closure. A quantifier with a bound $|t|$ costs nothing before an open formula, by part 3 of @cor:barm-tools.

For @eq:barm-composite the answer is $\Sigma^b_1$, and for the formula $C(u)$ of @eq:barm-jump with $i = 1$ it is $\Pi^b_2$. As in Chapter 8 the answer is an upper bound. That a number is composite can be said by an open formula, since primes have a fast test. The program does not see this.

::: check chk:barm-computing

1. How many rounds does `Roots` need for a number with 1000 binary digits? How many tests does a search from 0 on need for the largest such number?
2. Which numbers $s$ and $p$ does the program give for $\exists y \le t \; A \wedge \forall y \le t \; B$ with open $A$ and $B$?
3. The recursion of @ex:barm-unbounded has only $|z|$ rounds. In which line of @alg:barm-recursion does it become slow, if $k$ is so large that it never acts?
:::
