---
title: Computing densities, loads and energies
---

## The quotient at a rational point

Let $D$ be a set of $q \ge 2$ digits in base $b$, and let $\nu$ be the natural measure of the set of the numbers in $[0, 1]$ that have an expansion with digits from $D$. The mass of a ball is $F(x + r) - F(x - r)$, where $F(t) = \nu([0, t])$, because $\nu$ has no point masses. If $t \in [0, 1)$ has the first digit $a$ and the remainder $t' = bt - a$, then
$$ F(t) = \frac{\# \{ d \in D : d < a \}}{q} + \begin{cases} \frac1q F(t') & \text{if } a \in D , \\ 0 & \text{if } a \notin D . \end{cases} $$ {#eq:mdns-digit-rule}
For a rational $t$ with the denominator $N$, the remainders have the same denominator. So there are at most $N$ of them, and one of them repeats.

::: algorithm alg:mdns-density (The mass of a ball, exactly)
Input: $b$, $D$, and rational numbers $x$ and $r > 0$. Output: the exact mass $\nu(\overline{B}(x, r))$ and the quotient by $(2r)^s$ with $s = \log q/\log b$.
1. For $t = x + r$ and $t = x - r$ do steps 2 to 4. For $t \le 0$ take $F(t) = 0$, and for $t \ge 1$ take $F(t) = 1$.
2. Apply @eq:mdns-digit-rule again and again. Keep the sum $\Sigma$ of the first terms and the weight $w = q^{-k}$ after $k$ digits, and store both for each remainder.
3. If a digit is not in $D$, return $\Sigma$.
4. If a remainder $t'$ returns, with the old values $\Sigma_1, w_1$ and the new values $\Sigma_2, w_2$, then $\Sigma_1 + w_1 F(t') = \Sigma_2 + w_2 F(t')$. Solve this equation for $F(t')$ and return $\Sigma_1 + w_1 F(t')$.
5. Subtract the two values, and divide by $(2r)^s$.
:::

For example, $\frac14$ has the remainders $\frac14, \frac34, \frac14$. The equation is $F(\frac14) = \frac14 + \frac14 F(\frac14)$, so $F(\frac14) = \frac13$.

```go file=examples/N20/densities/densities.go region=distribution
// Distribution returns the mass of [0, t] for the natural measure of the set
// of all numbers in [0, 1] with digits from the given list in the given base.
// The list has at least two digits. The remainders of a rational t repeat, and
// then the mass x beyond the repeated remainder solves a linear equation.
func Distribution(base int64, digits []int64, t *big.Rat) *big.Rat {
    one := big.NewRat(1, 1)
    if t.Sign() <= 0 {
        return new(big.Rat)
    }
    if t.Cmp(one) >= 0 {
        return one
    }
    sum, w := new(big.Rat), one
    seen := map[string][2]*big.Rat{}
    for {
        if p, ok := seen[t.RatString()]; ok {
            x := new(big.Rat).Sub(sum, p[0])
            x.Quo(x, new(big.Rat).Sub(p[1], w))
            return x.Add(p[0], x.Mul(x, p[1]))
        }
        seen[t.RatString()] = [2]*big.Rat{sum, w}
        u := new(big.Rat).Mul(t, big.NewRat(base, 1))
        a := new(big.Int).Quo(u.Num(), u.Denom()).Int64()
        t = u.Sub(u, big.NewRat(a, 1))
        below, hit := int64(0), false
        for _, d := range digits {
            if d < a {
                below++
            }
            hit = hit || d == a
        }
        w = new(big.Rat).Mul(w, big.NewRat(1, int64(len(digits))))
        sum = new(big.Rat).Add(sum, new(big.Rat).Mul(w, big.NewRat(below, 1)))
        if !hit {
            return sum
        }
    }
}
```

The tests find the extreme values of @sec:mdns-opening and @sec:mdns-density over a fine grid of one period. For the four-corner set the function `Corner` counts the squares inside a ball around $0$ and the squares that the circle cuts. This gives a lower and an upper bound for the mass.

## Loads

The function `Loads` in the same file is the construction of @lem:mdns-greedy for $s = 1$ in the unit square, with whole numbers in units of the smallest side. For the $21$ squares of @fig:mdns-frostman the total load is $7$ units of $\frac18$, in each of two orders.

## Energies of finite stages

The step $k$ of the Cantor set has $2^k$ left end points. Give each of them the mass $2^{-k}$, and let $E_k(t)$ be the energy of order $t$ without the pairs $x = y$. With these pairs it would be $\infty$. We get

| $k$ | $E_k(0.5)$ | $E_k(s)$, $s = 0.6309$ | $E_k(0.7)$ |
| --- | --- | --- | --- |
| $4$ | $2.040$ | $2.650$ | $3.073$ |
| $6$ | $2.702$ | $3.988$ | $5.016$ |
| $8$ | $3.199$ | $5.327$ | $7.277$ |
| $10$ | $3.572$ | $6.665$ | $9.908$ |

The pairs in the same half are two copies of the step $k - 1$ with the ratio $\frac13$. So
$$ E_k(t) = \frac{3^t}{2} E_{k-1}(t) + J_k(t) , \qquad \tfrac12 \le J_k(t) \le \tfrac12 \cdot 3^t , $$
where $J_k$ comes from the pairs in different halves, at distances between $\frac13$ and $1$. For $t < s$ the factor $\frac{3^t}{2}$ is less than $1$, and the energies stay bounded. For $t = s$ they grow in a linear way, and for $t > s$ like $(3^t/2)^k$.

::: check chk:mdns-computing
1. How many different remainders can $t = \frac{5}{36}$ have in base $3$?
2. Compute $F(\frac{1}{10})$ for the Cantor measure with @alg:mdns-density.
3. Why do we leave out the pairs $x = y$ in $E_k(t)$, and why is this not needed for $\nu$ itself?
:::
