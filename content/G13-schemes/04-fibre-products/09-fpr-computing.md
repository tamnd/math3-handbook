---
title: Fibres over the integers by machine
---

## The shape of a fibre

Let $f \in \mathbb{Z}[x]$ and $X = \operatorname{Spec}\mathbb{Z}[x]/(f)$. The fibre over $p$ is $\operatorname{Spec}\mathbb{F}_p[x]/(\bar f)$, with $\bar f$ the reduction of $f$ modulo $p$. In @sec:aff-fibres we found its points from the irreducible factors of $\bar f$. Often we need only the shape of the fibre: how many points have the residue field $\mathbb{F}_{p^d}$ and the multiplicity $e$? The points with values in $\mathbb{F}_{p^d}$ answer this without a factorization. The elements of $\mathbb{F}_{p^d}$ are the roots of $x^{p^d} - x$, which has no multiple root. So $\gcd(\bar f, x^{p^d} - x)$ is the product of the different monic irreducible factors of $\bar f$ whose degree divides $d$.

::: algorithm alg:fpr-fibre (The shape of a fibre)
*Input:* $f \in \mathbb{Z}[x]$ and a prime number $p$ with $\bar f \ne 0$. *Output:* for all $d$ and $e$ the number $n_{d, e}$ of the points of $\operatorname{Spec}\mathbb{F}_p[x]/(\bar f)$ with the residue field $\mathbb{F}_{p^d}$ and the multiplicity $e$.

1. Put $g = \bar f$ and $d = 1$.
2. If $g$ is constant, stop. Compute $x^{p^d}$ modulo $g$ and $h = \gcd(g, x^{p^d} - x)$.
3. For $e = 1, 2, \dots$, as long as $h$ is not constant: replace $g$ by $g/h$, let $h' = \gcd(g, h)$ and $n_{d, e} = (\deg h - \deg h')/d$, and replace $h$ by $h'$.
4. Add $1$ to $d$ and go to step 2.
:::

*Why it is correct.* When step 2 begins, $g$ has no factor of a degree below $d$. So $h$ is the product of the different factors of degree $d$. In step 3, after $e$ divisions, $h'$ is the product of those that occur more than $e$ times. So $\deg h - \deg h'$ is $d$ times the number of those that occur exactly $e$ times. At the end of step 3 all factors of degree $d$ have been removed from $g$. The number of divisions is at most $\deg f$ for each $d$, and $x^{p^d}$ needs about $\log p$ multiplications modulo $g$ from $x^{p^{d-1}}$.

```go file=examples/G13/fibres/fibres.go region=fibre
g := R.Reduce(f)
x := []int{0, 1}
minusX, frob := []int{0, -1}, x
for d := 1; deg(g) > 0; d++ {
    frob = powMod(R, frob, p, g) // x^(p^d) modulo g
    h := gcd(R, g, R.Add(frob, minusX))
    for e := 1; deg(h) > 0; e++ { // h: the factors of degree d that occur e times or more
        g, _ = R.DivMod(g, h)
        next := gcd(R, g, h)
        if n := (deg(h) - deg(next)) / d; n > 0 {
            out = append(out, Points{Deg: d, Mult: e, N: n})
        }
        h = next
    }
}
```

## A cubic over all primes

Let $f = x^3 - x - 1$. The program gives the fibres in @fig:fpr-cubic-fibres.

| $p$ | $x^3 - x - 1$ modulo $p$ | the fibre |
| --- | --- | --- |
| $2$ | irreducible | one point with the residue field $\mathbb{F}_8$ |
| $5$ | $(x - 2)(x^2 + 2x + 3)$ | one point with $\mathbb{F}_5$, one point with $\mathbb{F}_{25}$ |
| $23$ | $(x - 3)(x - 10)^2$ | two points with $\mathbb{F}_{23}$, one of them double |
| $59$ | $(x - 4)(x - 13)(x - 42)$ | three points with $\mathbb{F}_{59}$ |

::: figure fig:fpr-cubic-fibres {fig=g13-fpr-cubic-fibres width=1.0}
The scheme $\operatorname{Spec}\mathbb{Z}[x]/(x^3 - x - 1)$ over the prime numbers to $59$. A small dot is a point with the residue field $\mathbb{F}_p$. A ring with a number is a point with a residue field of this degree. Over $23$ there is a double point.
:::

In all fibres the sum of degree times multiplicity is $3$. For a geometric view we base-change the fibre to $\overline{\mathbb{F}}_p$. Then the residue degrees disappear. The geometric fibre has three points for $p \ne 23$, and it is not reduced for $p = 23$. A double root of $\bar f$ exists exactly when $p$ divides the discriminant of $f$, which is $4 - 27 = -23$. The field $\mathbb{F}_p$ is perfect, so by @prop:fpr-perfect the fibre is reduced exactly when the geometric fibre is reduced. So $23$ is the only prime with a fibre that is not reduced.

Which of the three shapes appears over a prime $p$? One can prove that no congruence condition on $p$ answers this; the reason is that the Galois group $S_3$ is not abelian. We do not use it. In @exr:fpr-frequencies you count the shapes.

## Counting points with values in a finite ring

For the circle we asked for the solutions modulo $m$. This is a question on $C(\mathbb{Z}/m)$, not on a fibre. To test all pairs $(x, y)$ takes $m^2$ steps. It is better to sort by the value of $x^2$.

::: algorithm alg:fpr-count (Solutions of a sum of two squares)
*Input:* $m \ge 1$. *Output:* the number of the pairs $(x, y)$ in $\mathbb{Z}/m$ with $x^2 + y^2 = 1$.

1. For each $s \in \mathbb{Z}/m$ let $r_s$ be the number of the $x$ with $x^2 = s$. One pass over all $x$ gives all $r_s$.
2. Return $\sum_s r_s\,r_{1 - s}$.
:::

*Why it is correct.* The scheme $C$ is a fibre product: the pairs of two points of $\mathbb{A}^1_{\mathbb{Z}}$ for which $x^2$ and $1 - y^2$ are equal. So $C(\mathbb{Z}/m)$ is the fibre product of two copies of the set $\mathbb{Z}/m$ over $\mathbb{Z}/m$ (@eq:fpr-functor), and we count it fibre by fibre. The algorithm needs $2m$ steps.

```go file=examples/G13/fibres/fibres.go region=count
roots := make([]int, m) // roots[s] is the number of x in Z/m with x^2 = s
for x := range m {
    roots[x*x%m]++
}
n := 0
for s := range m {
    n += roots[s] * roots[(1-s+m)%m]
}
return n
```

The numbers are those of the table in @sec:fpr-opening. Let $N(m)$ be the number of solutions modulo $m$. By the Chinese remainder theorem, $N(mn) = N(m)N(n)$ for $m$ and $n$ without a common factor. For example, $N(12) = N(4)N(3) = 8 \cdot 4 = 32$. The program also gives $N(2^k) = 2^{k + 1}$ for $2 \le k \le 11$.

::: check chk:fpr-computing
1. Apply @alg:fpr-fibre by hand to $f = x^4 + 2x^2 + 1$ and $p = 3$.
2. Find the fibre of $\operatorname{Spec}\mathbb{Z}[x]/(2x - 1)$ over $2$ and over $3$.
3. How many points with values in $\mathbb{F}_{125}$ has the fibre of $\operatorname{Spec}\mathbb{Z}[x]/(x^3 - x - 1)$ over $5$? How many has it with values in $\mathbb{F}_{25}$?
4. Find $N(1000)$ from the statements above and $N(5^k) = 5^{k - 1}N(5)$.
:::
